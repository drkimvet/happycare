import { getDestination } from "./destinations";

export const SEX_OPTIONS = ["male", "female", "neutered", "spayed"] as const;
export type Sex = (typeof SEX_OPTIONS)[number];

export type Intake = {
  street: string;
  city: string;
  state: string;
  breed: string;
  sex: string;
  dateOfBirth: string;
  color: string;
  microchip: string;
  travelDate: string;
  rabiesDate: string;
  rabiesProduct: string;
  rabiesExpires: string;
  titerDate: string;
  titerLab: string;
  titerResult: string;
  consignee: string;
};

export const EMPTY_INTAKE: Intake = {
  street: "",
  city: "",
  state: "",
  breed: "",
  sex: "",
  dateOfBirth: "",
  color: "",
  microchip: "",
  travelDate: "",
  rabiesDate: "",
  rabiesProduct: "",
  rabiesExpires: "",
  titerDate: "",
  titerLab: "",
  titerResult: "",
  consignee: "",
};

const DATE = /^\d{4}-\d{2}-\d{2}$/;
const MICROCHIP = /^[A-Za-z0-9]{9,15}$/;

export function pickIntake(raw: Record<string, unknown>): Intake {
  const out = { ...EMPTY_INTAKE };
  for (const key of Object.keys(EMPTY_INTAKE) as (keyof Intake)[]) {
    out[key] = String(raw[key] ?? "").trim();
  }
  if (out.state) out.state = out.state.toUpperCase();
  if (out.sex) out.sex = out.sex.toLowerCase();
  if (out.microchip) out.microchip = out.microchip.replace(/\s+/g, "").toUpperCase();
  return out;
}

function needDate(value: string, label: string): string | null {
  if (!value) return `Enter ${label}.`;
  if (!DATE.test(value)) return `Use a calendar date for ${label}.`;
  return null;
}

export function validateIntake(
  service: string,
  destination: string,
  intake: Intake,
): string | null {
  const visit = service === "house-call" || service === "usda-certificate";
  if (visit) {
    if (intake.street.length < 4 || intake.street.length > 120) {
      return "Enter the street address.";
    }
    if (intake.city.length < 2 || intake.city.length > 80) {
      return "Enter the city.";
    }
    if (intake.state !== "NY" && intake.state !== "NJ") {
      return "House calls and certificates are New York and New Jersey only.";
    }
  }

  if (service !== "usda-certificate") return null;

  if (intake.breed.length < 2 || intake.breed.length > 80) return "Enter the breed.";
  if (!SEX_OPTIONS.includes(intake.sex as Sex)) return "Choose the pet’s sex.";
  const dob = needDate(intake.dateOfBirth, "date of birth");
  if (dob) return dob;
  if (intake.color.length < 2 || intake.color.length > 80) {
    return "Enter the color and markings.";
  }

  const dest = getDestination(destination);
  if (dest && dest.slug !== "puerto-rico") {
    if (!MICROCHIP.test(intake.microchip)) {
      return "Enter the ISO microchip number (9–15 characters).";
    }
  } else if (intake.microchip && !MICROCHIP.test(intake.microchip)) {
    return "Enter a valid microchip number, or leave it blank.";
  }

  const travel = needDate(intake.travelDate, "travel date");
  if (travel) return travel;
  const rabies = needDate(intake.rabiesDate, "rabies vaccination date");
  if (rabies) return rabies;
  if (intake.rabiesProduct.length < 2 || intake.rabiesProduct.length > 80) {
    return "Enter the rabies vaccine product.";
  }
  const expires = needDate(intake.rabiesExpires, "rabies expiration");
  if (expires) return expires;

  if (intake.titerDate && !DATE.test(intake.titerDate)) {
    return "Use a calendar date for the FAVN draw.";
  }
  if (intake.titerLab.length > 80) return "Keep the titer lab name short.";
  if (intake.titerResult.length > 40) return "Keep the titer result short.";
  if (intake.consignee.length > 200) return "Keep the destination address under 200 characters.";

  return null;
}

export function serializeIntake(intake: Intake): string {
  return JSON.stringify(intake);
}

export function parseStoredIntake(raw: string | null | undefined): Intake {
  if (!raw) return { ...EMPTY_INTAKE };
  try {
    const parsed = JSON.parse(raw) as Record<string, unknown>;
    return pickIntake(parsed);
  } catch {
    return { ...EMPTY_INTAKE };
  }
}

export function sexLabel(value: string): string {
  switch (value) {
    case "male":
      return "Male";
    case "female":
      return "Female";
    case "neutered":
      return "Neutered male";
    case "spayed":
      return "Spayed female";
    default:
      return value;
  }
}
