export type Requirement = "yes" | "no" | "timed" | "recommended";

export type Destination = {
  slug: string;
  name: string;
  region: string;
  happyCareCents: number;
  aphisCents: number | null;
  aphisNote: string;
  vehcs: string;
  dewormer: Requirement;
  dewormerDetail: string;
  titer: Requirement;
  titerDetail: string;
  timeline: string;
  clock: string;
  notes: string;
  source: string;
};

/** Listed Happy Care professional fees. APHIS endorsement and FAVN lab fees are separate. */
export const DESTINATIONS: Destination[] = [
  {
    slug: "puerto-rico",
    name: "Puerto Rico",
    region: "U.S. territory",
    happyCareCents: 14500,
    aphisCents: null,
    aphisNote: "None. Interstate CVI, not an export certificate.",
    vehcs: "Not used. Interstate health certificate.",
    dewormer: "timed",
    dewormerDetail: "External parasites within 72 hours of entry, written on the certificate.",
    titer: "no",
    titerDetail: "Not required.",
    timeline: "Exam and parasite treatment in the 72 hours before travel. Certificate valid 30 days.",
    clock: "72 hours",
    notes: "Rabies within 6 months if over 4 months old. Microchip or ID tag. Not a VEHCS export.",
    source: "https://www.aphis.usda.gov/media/document/1546/file",
  },
  {
    slug: "dominican-republic",
    name: "Dominican Republic",
    region: "Caribbean",
    happyCareCents: 17500,
    aphisCents: 10100,
    aphisNote: "APHIS $101 (no lab tests). Digital VEHCS endorsement accepted.",
    vehcs: "Issue and digital endorsement in VEHCS. Print the endorsed PDF to travel.",
    dewormer: "yes",
    dewormerDetail:
      "Internal and external parasite treatment. Name the product and active ingredient on the certificate. Exam within 72 hours of departure.",
    titer: "no",
    titerDetail: "Not required to enter the D.R.",
    timeline: "If rabies is a first dose, wait 30 days. Then exam, dewormer, and certificate in the last 72 hours.",
    clock: "72 hours + rabies wait",
    notes: "Inactivated rabies, 30 days to 12 months before departure (boosters: no extra 30-day wait).",
    source: "https://www.aphis.usda.gov/pet-travel/us-to-another-country-export/pet-travel-us-dominican-republic",
  },
  {
    slug: "brazil",
    name: "Brazil",
    region: "South America",
    happyCareCents: 17500,
    aphisCents: 10100,
    aphisNote: "APHIS $101 (no lab tests). Digital VEHCS endorsement accepted.",
    vehcs: "Issue and digital endorsement in VEHCS. Certificate valid 60 days from the day it is signed.",
    dewormer: "timed",
    dewormerDetail: "Broad-spectrum internal and external treatment within 15 days before the certificate is signed.",
    titer: "no",
    titerDetail: "Not required.",
    timeline: "Treat parasites, then the exam and VEHCS certificate. Fly while the 60-day certificate is still valid.",
    clock: "2–3 weeks",
    notes: "Sequence is treat, certify, fly. Rabies if the animal is over 90 days old.",
    source: "https://www.aphis.usda.gov/pet-travel/us-to-another-country-export/pet-travel-us-brazil",
  },
  {
    slug: "chile",
    name: "Chile",
    region: "South America",
    happyCareCents: 19500,
    aphisCents: 10100,
    aphisNote: "APHIS $101 (no lab tests). Digital VEHCS endorsement accepted.",
    vehcs: "Issue and digital endorsement in VEHCS. Certificate valid 10 days (Chile may extend 5).",
    dewormer: "timed",
    dewormerDetail: "Internal and external treatment 5 to 30 days before the certificate is issued.",
    titer: "no",
    titerDetail: "Not required.",
    timeline:
      "ISO microchip. Primary rabies at least 21 days before entry. Deworm in the 5–30 day window. Exam in the 10 days before the certificate. Certificate last.",
    clock: "3–4 weeks",
    notes: "Chile may place the animal under official observation for 30 days after arrival.",
    source: "https://www.aphis.usda.gov/pet-travel/us-to-another-country-export/pet-travel-us-chile",
  },
  {
    slug: "germany",
    name: "Germany",
    region: "European Union",
    happyCareCents: 22500,
    aphisCents: 10100,
    aphisNote: "APHIS $101. Ink endorsement required — prepaid return label in VEHCS.",
    vehcs: "Issue in VEHCS. APHIS ink-signs and embosses. Mail-back. Endorse within 10 days of EU arrival.",
    dewormer: "no",
    dewormerDetail:
      "Not required for Germany. Tapeworm (praziquantel) is only if the dog later enters Finland, Ireland, Malta, Northern Ireland, or Norway — done by an EU veterinarian 1–5 days before that border.",
    titer: "no",
    titerDetail: "Not required from the United States.",
    timeline:
      "ISO chip before rabies. Primary rabies: wait 21 days (some labels 30). Booster with no lapse: may travel the same day. Non-commercial certificate valid 30 days.",
    clock: "3–6 weeks",
    notes:
      "Nobivac NXT Rabies does not meet EU or UK entry. Nobivac 1 and Nobivac 3 do. Chip must be scanned before every rabies dose.",
    source: "https://www.aphis.usda.gov/pet-travel/us-to-another-country-export/pet-travel-us-germany",
  },
  {
    slug: "japan",
    name: "Japan",
    region: "East Asia",
    happyCareCents: 29500,
    aphisCents: 16000,
    aphisNote: "APHIS $160 when the FAVN titer is a lab test on the certificate (1–2 tests).",
    vehcs: "Issue in VEHCS after the 180-day wait is complete. Digital endorsement accepted.",
    dewormer: "recommended",
    dewormerDetail:
      "Japan recommends nematode and tapeworm treatment, plus flea/mite treatment, no more than 4 days before boarding.",
    titer: "yes",
    titerDetail:
      "FAVN ≥ 0.5 IU/ml at Kansas State or the DOD rabies lab. Then wait 180 days from the blood draw before arrival. Titer valid 2 years from sampling.",
    timeline:
      "ISO chip, then two inactivated rabies vaccines ≥ 30 days apart, then FAVN, then 180 days. Notify Japan AQS at least 40 days before arrival.",
    clock: "7+ months",
    notes:
      "Happy Care fee covers the titer draw, records, and the later VEHCS certificate. Kansas State’s lab fee is billed by the lab. Live-virus and RNA rabies vaccines are not accepted.",
    source: "https://www.aphis.usda.gov/pet-travel/us-to-another-country-export/pet-travel-us-japan",
  },
];

export const TRAVEL_AS_OF = "December 2026";

export function getDestination(slug: string): Destination | undefined {
  return DESTINATIONS.find((item) => item.slug === slug);
}

export function minDestinationCents(): number {
  return Math.min(...DESTINATIONS.map((item) => item.happyCareCents));
}

export function requirementLabel(value: Requirement): string {
  switch (value) {
    case "yes":
      return "Required";
    case "timed":
      return "Timed";
    case "recommended":
      return "Recommended";
    default:
      return "Not required";
  }
}
