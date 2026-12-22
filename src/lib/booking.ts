import { getService, type CatalogItem, type ServiceSlug } from "./catalog";
import { getDestination } from "./destinations";
import { EMPTY_INTAKE, pickIntake, validateIntake, type Intake } from "./intake";

export type BookingInput = {
  service: string;
  clientName: string;
  email: string;
  phone?: string;
  zip?: string;
  petName?: string;
  species?: string;
  preferredDate?: string;
  notes?: string;
  amountDollars?: string;
  destination?: string;
} & Partial<Intake>;

export type ValidBooking = {
  service: CatalogItem;
  clientName: string;
  email: string;
  phone: string;
  zip: string;
  petName: string;
  species: string;
  preferredDate: string;
  notes: string;
  amountCents: number;
  destination: string;
  intake: Intake;
};

const NY_NJ_ZIP = /^(0[78]\d{3}|1[0-4]\d{3}|00501|06390)$/;
const EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
const MAX_NOTES = 800;
const MAX_NAME = 80;

export function normalizePhone(raw: string): string {
  return raw.replace(/\D/g, "");
}

export function isNyNjZip(zip: string): boolean {
  return NY_NJ_ZIP.test(zip.trim());
}

export function parseAmountDollars(raw: string, item: CatalogItem): number | null {
  const cleaned = raw.replace(/[$,\s]/g, "");
  if (!/^\d+(\.\d{1,2})?$/.test(cleaned)) return null;
  const cents = Math.round(Number(cleaned) * 100);
  if (!Number.isFinite(cents)) return null;
  const min = item.minCents ?? 100;
  const max = item.maxCents ?? 1_000_000;
  if (cents < min || cents > max) return null;
  return cents;
}

export function validateBooking(input: BookingInput):
  | { ok: true; value: ValidBooking }
  | { ok: false; error: string } {
  const service = getService(input.service);
  if (!service) return { ok: false, error: "Unknown service." };

  const clientName = String(input.clientName ?? "").trim();
  if (clientName.length < 2 || clientName.length > MAX_NAME) {
    return { ok: false, error: "Enter your name." };
  }

  const email = String(input.email ?? "").trim().toLowerCase();
  if (!EMAIL.test(email) || email.length > 120) {
    return { ok: false, error: "Enter a valid email." };
  }

  const phone = normalizePhone(String(input.phone ?? ""));
  if (service.slug !== "invoice") {
    if (phone.length !== 10) return { ok: false, error: "Enter a 10-digit U.S. phone number." };
  } else if (phone && phone.length !== 10) {
    return { ok: false, error: "Enter a 10-digit U.S. phone number, or leave it blank." };
  }

  const zip = String(input.zip ?? "").trim();
  if (service.slug === "house-call" || service.slug === "usda-certificate") {
    if (!isNyNjZip(zip)) {
      return { ok: false, error: "House calls and certificates are NY and NJ only. Enter a 5-digit zip." };
    }
  } else if (service.slug === "telemedicine" && zip && !isNyNjZip(zip)) {
    return { ok: false, error: "Telemedicine is for New York and New Jersey clients." };
  } else if (zip && !/^\d{5}$/.test(zip)) {
    return { ok: false, error: "Enter a 5-digit zip, or leave it blank." };
  }

  const petName = String(input.petName ?? "").trim();
  const species = String(input.species ?? "").trim().toLowerCase();
  if (service.slug !== "invoice") {
    if (petName.length < 1 || petName.length > MAX_NAME) {
      return { ok: false, error: "Enter the pet's name." };
    }
    if (species !== "dog" && species !== "cat") {
      return { ok: false, error: "Happy Care sees dogs and cats." };
    }
  }

  const preferredDate = String(input.preferredDate ?? "").trim();
  if (service.slug !== "invoice" && preferredDate && !/^\d{4}-\d{2}-\d{2}$/.test(preferredDate)) {
    return { ok: false, error: "Use a calendar date." };
  }

  const notes = String(input.notes ?? "").trim();
  if (notes.length > MAX_NOTES) return { ok: false, error: "Keep notes under 800 characters." };

  let amountCents: number;
  let destination = "";
  if (service.slug === "usda-certificate") {
    const dest = getDestination(String(input.destination ?? ""));
    if (!dest) {
      return { ok: false, error: "Choose the destination country." };
    }
    destination = dest.slug;
    amountCents = dest.happyCareCents;
  } else if (service.priceCents != null) {
    amountCents = service.priceCents;
  } else {
    const parsed = parseAmountDollars(String(input.amountDollars ?? ""), service);
    if (parsed == null) {
      return {
        ok: false,
        error: `Enter an amount between $25 and $10,000.`,
      };
    }
    amountCents = parsed;
  }

  const intake =
    service.slug === "invoice" ? { ...EMPTY_INTAKE } : pickIntake(input as Record<string, unknown>);
  const intakeError = validateIntake(service.slug, destination, intake);
  if (intakeError) return { ok: false, error: intakeError };

  return {
    ok: true,
    value: {
      service,
      clientName,
      email,
      phone,
      zip,
      petName,
      species,
      preferredDate,
      notes,
      amountCents,
      destination,
      intake,
    },
  };
}

export function serviceSlug(value: ValidBooking): ServiceSlug {
  return value.service.slug;
}
