import { minDestinationCents } from "./destinations";

export type ServiceSlug = "house-call" | "telemedicine" | "usda-certificate" | "invoice";

export type CatalogItem = {
  slug: ServiceSlug;
  name: string;
  short: string;
  priceCents: number | null;
  minCents?: number;
  maxCents?: number;
  blurb: string;
  includes: string[];
};

export const PRACTICE = {
  name: "Happy Care",
  doctor: "Dr. Yujin Kim, DVM, PhD",
  region: "New York and New Jersey",
  nyLicense: "015460",
  njLicense: "29VI00839300",
  usda: "090773",
  usdaThrough: "November 2028",
};

export const SERVICES: CatalogItem[] = [
  {
    slug: "house-call",
    name: "House-call exam",
    short: "A veterinary exam in the home. Dogs and cats.",
    priceCents: 32500,
    blurb:
      "Travel is included for Manhattan, Brooklyn, Queens, Jersey City, and Hoboken. Other New York or New Jersey zips are quoted before the visit is confirmed. Diagnostics, medications, and procedures are billed after if needed.",
    includes: [
      "Physical exam",
      "Travel in the listed boroughs and cities",
      "A written plan after the visit",
    ],
  },
  {
    slug: "telemedicine",
    name: "Telemedicine consult",
    short: "A scheduled video visit for NY or NJ clients.",
    priceCents: 8900,
    blurb:
      "Use this for follow-up, travel questions, or a first conversation. It is not an emergency line. New York and New Jersey still require an in-person exam when the case needs one. The fee is refunded if Dr. Kim cannot take the slot.",
    includes: ["25-minute video visit", "NY or NJ clients", "Same-day written notes"],
  },
  {
    slug: "usda-certificate",
    name: "USDA health certificate",
    short: "VEHCS certificates. Fees follow the destination — titer, dewormer, and timeline.",
    priceCents: 14500,
    blurb:
      "Certificates are issued in USDA VEHCS (Veterinary Export Health Certification System). Pick the country on the chart. The Happy Care fee is the exam, treatments given at the visit, and the certificate. APHIS endorsement and Kansas State FAVN lab fees are separate.",
    includes: [
      "VEHCS certificate for the listed country",
      "Exam in the destination’s time window",
      "Dogs and cats",
    ],
  },
  {
    slug: "invoice",
    name: "Pay a balance",
    short: "A quoted fee, remaining balance, or clinic invoice.",
    priceCents: null,
    minCents: 2500,
    maxCents: 1_000_000,
    blurb:
      "Enter the amount Dr. Kim quoted. Use the memo from the invoice or text so the payment is matched.",
    includes: ["Card payment through Stripe", "Receipt to your email"],
  },
];

export function getService(slug: string): CatalogItem | undefined {
  return SERVICES.find((item) => item.slug === slug);
}

export function formatUsd(cents: number): string {
  return new Intl.NumberFormat("en-US", {
    style: "currency",
    currency: "USD",
    maximumFractionDigits: cents % 100 === 0 ? 0 : 2,
  }).format(cents / 100);
}

export function listedPrice(item: CatalogItem): string {
  if (item.priceCents == null) return "Quoted";
  if (item.slug === "usda-certificate") return `From ${formatUsd(minDestinationCents())}`;
  return formatUsd(item.priceCents);
}

export function stripeConfigured(): boolean {
  return (process.env.STRIPE_SECRET_KEY?.trim() ?? "") !== "";
}
