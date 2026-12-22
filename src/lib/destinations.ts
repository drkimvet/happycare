import { USDA } from "./usda";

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
  aphisUpdated: string;
  steps: string[];
  bring: string[];
  returnNote: string;
};

/** Listed Happy Care professional fees. APHIS endorsement and FAVN lab fees are separate. */
export const DESTINATIONS: Destination[] = [
  {
    slug: "puerto-rico",
    name: "Puerto Rico",
    region: "U.S. territory",
    happyCareCents: 14500,
    aphisCents: null,
    aphisNote: "None. Interstate CVI. APHIS does not endorse state-to-state certificates.",
    vehcs: "Not used. Interstate health certificate signed by an accredited veterinarian.",
    dewormer: "timed",
    dewormerDetail: "External parasites within 72 hours of entry, written on the certificate.",
    titer: "no",
    titerDetail: "Not required.",
    timeline: "Exam and parasite treatment in the 72 hours before travel. Certificate valid 30 days.",
    clock: "72 hours",
    notes: "Dogs and cats over 4 months: rabies within 6 months. Microchip or metal ID tag. No PRDA import permit.",
    source: USDA.puertoRicoPdf,
    aphisUpdated: "July 3, 2023 (PRDA rules posted by APHIS)",
    steps: [
      "This is travel inside the United States, not an export. USDA VEHCS is not used.",
      "Book online with your address, pet ID, and rabies dates.",
      "Dr. Kim examines the animal, treats for external parasites, and issues an interstate health certificate valid 30 days from the exam.",
      "The certificate must state the animal did not originate in a rabies-quarantined area and that external-parasite treatment was given within 72 hours of entry.",
      "Dogs and cats over 4 months need rabies vaccination within 6 months of shipment and an official ID (microchip or collar with metal tag).",
      "Carry the original certificate. Airlines may add their own rules.",
    ],
    bring: [
      "Rabies certificate",
      "Microchip number or ID tag",
      "Travel date so the 72-hour parasite window and 30-day certificate both fit",
    ],
    returnNote:
      "Puerto Rico is a U.S. territory. Returning to New York or New Jersey is interstate movement, not a CDC dog import from a foreign country.",
  },
  {
    slug: "dominican-republic",
    name: "Dominican Republic",
    region: "Caribbean",
    happyCareCents: 17500,
    aphisCents: 10100,
    aphisNote: "APHIS $101 when no laboratory tests are on the certificate. Digital VEHCS endorsement.",
    vehcs: "Issue and digital endorsement in VEHCS. Print the endorsed PDF and travel with that paper copy.",
    dewormer: "yes",
    dewormerDetail:
      "Internal and external parasite treatment named on the APHIS Dominican Republic certificate. Exam in the 72 hours before departure.",
    titer: "no",
    titerDetail: "Not required to enter the D.R.",
    timeline: "First rabies: wait 30 days. Then exam, dewormer, and VEHCS certificate in the last 72 hours.",
    clock: "72 hours + rabies wait",
    notes: "If the animal is 12 weeks or older, it must be rabies-vaccinated and 30 days must have elapsed before travel.",
    source: "https://www.aphis.usda.gov/pet-travel/us-to-another-country-export/pet-travel-us-dominican-republic",
    aphisUpdated: "July 30, 2025",
    steps: [
      "Book online. Enter owner, pet, microchip if present, rabies dates, and travel date.",
      "APHIS: if the animal is 12 weeks or older, it must be vaccinated against rabies and 30 days must pass before travel. Younger animals use a different statement on the certificate.",
      "Dr. Kim examines the animal, records parasite treatment on the APHIS Dominican Republic certificate, and submits it in VEHCS for digital endorsement.",
      "Print the endorsed PDF. A paper copy must travel with the animal.",
      "Check your airline. APHIS does not set cabin or cargo rules.",
    ],
    bring: ["Rabies certificate with product, date, and expiration", "Travel itinerary", "Microchip number if implanted"],
    returnNote:
      "The Dominican Republic is a CDC high-risk country for dog rabies. Before a dog leaves the United States, a USDA-accredited veterinarian must complete CDC’s Certification of U.S.-Issued Rabies Vaccination. That form cannot be issued after the dog has left. Use CDC’s Dog Importation Navigator before you fly home.",
  },
  {
    slug: "brazil",
    name: "Brazil",
    region: "South America",
    happyCareCents: 17500,
    aphisCents: 10100,
    aphisNote: "APHIS $101 when no laboratory tests are on the certificate. Digital VEHCS endorsement.",
    vehcs: "Issue and digital endorsement in VEHCS. Certificate valid 60 days from the day it is signed.",
    dewormer: "timed",
    dewormerDetail: "Broad-spectrum internal and external treatment as required on the APHIS Brazil certificate, typically within 15 days before it is signed.",
    titer: "no",
    titerDetail: "Not required.",
    timeline: "Treat parasites, then the exam and VEHCS certificate. Arrive in Brazil while the 60-day certificate is still valid.",
    clock: "2–3 weeks",
    notes: "APHIS: the health certificate is valid 60 days from the day the USDA-accredited veterinarian signs it, and it must still be valid on arrival in Brazil.",
    source: "https://www.aphis.usda.gov/pet-travel/us-to-another-country-export/pet-travel-us-brazil",
    aphisUpdated: "July 23, 2026",
    steps: [
      "Book online with owner, pet, rabies, and travel date.",
      "Dr. Kim treats parasites as the APHIS Brazil certificate requires, examines the animal, and signs the certificate in VEHCS.",
      "APHIS digitally endorses it. Print the PDF. The paper copy travels with the animal.",
      "The certificate is valid 60 days from the signature date and must still be valid when the animal arrives in Brazil.",
      "Dogs and cats only. Other species often need a MAPA import authorization in Brazil.",
    ],
    bring: ["Rabies certificate", "Travel date so the 60-day window covers arrival", "Microchip number if implanted"],
    returnNote:
      "Brazil is a CDC high-risk country for dog rabies. Before a dog leaves the United States, complete CDC’s Certification of U.S.-Issued Rabies Vaccination. It cannot be issued after departure.",
  },
  {
    slug: "chile",
    name: "Chile",
    region: "South America",
    happyCareCents: 19500,
    aphisCents: 10100,
    aphisNote: "APHIS $101 when no laboratory tests are on the certificate. Digital VEHCS endorsement.",
    vehcs: "Issue and digital endorsement in VEHCS. Print the endorsed PDF.",
    dewormer: "timed",
    dewormerDetail: "Internal and external treatment in the window stated on the APHIS Chile certificate (commonly 5–30 days before issue).",
    titer: "no",
    titerDetail: "Not required.",
    timeline:
      "ISO microchip. Primary rabies at least 21 days before entry. Deworm in the certificate window. Exam, then VEHCS. Chile may observe the animal 30 days after arrival.",
    clock: "3–4 weeks",
    notes: "Consulate endorsement is not required for personal dogs or cats. If the pet is too young for rabies, contact Chilean animal-health officials before you book.",
    source: "https://www.aphis.usda.gov/pet-travel/us-to-another-country-export/pet-travel-us-chile",
    aphisUpdated: "August 20, 2025",
    steps: [
      "Read the APHIS Chile page and the posted International Health Certificate PDF. Those documents are the rules.",
      "Book online. Have an ISO microchip and a current rabies vaccine when the animal is old enough.",
      "Dr. Kim completes the APHIS Chile certificate (identification, rabies, parasite treatment, exam) and submits it in VEHCS for digital endorsement.",
      "Print the endorsed PDF. Consulate legalization is not required for personal dogs or cats.",
      "Chile may place the animal under official observation for at least 30 days after arrival.",
    ],
    bring: ["ISO microchip number", "Rabies certificate", "Travel date"],
    returnNote:
      "Chile is not on CDC’s April 15, 2026 high-risk list for dog rabies. Still check CDC’s Dog Importation Navigator before a dog returns to the United States. USDA/APHIS destination rules are separate from CDC import rules.",
  },
  {
    slug: "germany",
    name: "Germany",
    region: "European Union",
    happyCareCents: 22500,
    aphisCents: 10100,
    aphisNote: "APHIS $101. Ink endorsement required — prepaid return label in VEHCS.",
    vehcs: "Issue in VEHCS. APHIS ink-signs and embosses. Mail-back. Endorse within 10 days of EU arrival for non-commercial movement.",
    dewormer: "no",
    dewormerDetail:
      "Not required for Germany. Tapeworm (praziquantel) is only if the dog later enters Finland, Ireland, Malta, Northern Ireland, or Norway — given by an EU veterinarian 1–5 days before that border.",
    titer: "no",
    titerDetail: "Not required from the United States.",
    timeline:
      "ISO chip before rabies. Primary rabies: wait 21 days (some labels 30). Booster with no lapse: may travel the same day. Non-commercial EU certificate valid 30 days. New EU forms required from October 2026.",
    clock: "3–6 weeks",
    notes:
      "Nobivac NXT Rabies does not meet EU or UK entry (U.S. approval November 2, 2026). Nobivac 1 and Nobivac 3 do. New non-commercial EU certificates took effect October 1, 2026 (EU 2026/131 and EU 2026/848).",
    source: "https://www.aphis.usda.gov/pet-travel/us-to-another-country-export/pet-travel-us-germany",
    aphisUpdated: "September 2, 2026",
    steps: [
      "Confirm the pet will travel as non-commercial (owner or a designated person on the same movement, five or fewer pets) or commercial (unaccompanied, six or more, or change of owner). The certificate type is different.",
      "Implant an ISO 11784/11785 microchip before the rabies vaccine used for travel. The veterinarian must scan the chip before every rabies dose. Vaccines given before the chip do not count for the EU.",
      "Do not use Nobivac NXT Rabies. Use Nobivac 1 or Nobivac 3, or another product that meets EU 2020/688 Annex VII Part I.",
      "Primary rabies: wait at least 21 days, or the manufacturer’s immunity period if longer (some labels 30 days). A U.S. primary is valid 1 year even if the product is labeled 3 years. A booster given with no lapse needs no extra wait. Bring every rabies certificate that shows no gap.",
      "From October 1, 2026, APHIS requires the new EU non-commercial health certificate (EU 2026/131). Dr. Kim issues it in VEHCS. APHIS ink-signs and embosses. You provide a prepaid return label. The endorsed paper copy travels with the animal.",
      "Non-commercial: USDA must endorse within 10 days of EU arrival; the certificate is valid 30 days after issue. Commercial: exam within 48 hours of leaving the United States.",
      "The owner or designated person signs the declaration page. Keep it with the certificate.",
    ],
    bring: [
      "ISO microchip number",
      "Every rabies certificate since the primary after the chip (no lapse)",
      "Flight that matches owner travel (non-commercial) or cargo details (commercial)",
      "Prepaid mailer if you need the ink-endorsed original back quickly",
    ],
    returnNote:
      "Germany is not on CDC’s April 15, 2026 high-risk list. Still use CDC’s Dog Importation Navigator before a dog returns. If you later take the dog to Finland, Ireland, Malta, Northern Ireland, or Norway, an EU veterinarian must give praziquantel 1–5 days before that entry.",
  },
  {
    slug: "japan",
    name: "Japan",
    region: "East Asia",
    happyCareCents: 29500,
    aphisCents: 16000,
    aphisNote: "APHIS $160 when the FAVN titer is a lab test on the certificate (1–2 tests). Digital endorsement for dogs and cats.",
    vehcs: "Issue in VEHCS after the 180-day wait is complete. Digital endorsement. Print the endorsed PDF.",
    dewormer: "recommended",
    dewormerDetail:
      "Japan recommends nematode and tapeworm treatment, plus flea/mite treatment, no more than 4 days before boarding.",
    titer: "yes",
    titerDetail:
      "FAVN ≥ 0.5 IU/ml at Kansas State or the DOD rabies lab (MAFF-approved). Then wait 180 days from the blood draw before arrival. Titer valid 2 years from sampling.",
    timeline:
      "ISO chip, then two inactivated rabies vaccines ≥ 30 days apart, then FAVN, then 180 days. Notify Japan AQS at least 40 days before arrival.",
    clock: "7+ months",
    notes:
      "Live-virus and RNA rabies vaccines are not accepted. Form AC (or Form A plus Form C / 7001) is endorsed by APHIS. Happy Care’s fee covers the titer draw, records, and the later VEHCS certificate. Kansas State bills its own lab fee.",
    source: "https://www.aphis.usda.gov/pet-travel/us-to-another-country-export/pet-travel-us-japan",
    aphisUpdated: "December 1, 2026",
    steps: [
      "Start 7 or more months before arrival. Book the titer visit first, then the certificate visit after the wait.",
      "Implant an ISO 11784/11785 microchip on or before the first rabies vaccine (the chip day may be the same day as the first dose).",
      "Give two inactivated rabies vaccines at least 30 days apart after the chip. The animal must be at least 91 days old at the first dose. Live-virus and RNA vaccines are not accepted.",
      "Draw FAVN blood on or after the second vaccine, at Kansas State or the DOD laboratory. Result must be ≥ 0.5 IU/ml. The result is valid 2 years from the sample date.",
      "Wait 180 days from the blood draw before the animal arrives in Japan. Arrival earlier means quarantine in Japan for the remaining days.",
      "Notify Japan Animal Quarantine Service at least 40 days before arrival (dog or cat import notification).",
      "After the wait, Dr. Kim examines the animal (dogs: free of clinical rabies and leptospirosis), completes Japan Form AC in VEHCS, and APHIS digitally endorses it. Print the PDF.",
      "Japan recommends DHPP-type vaccines for dogs and FVRCP for cats 30 days before arrival if the animal is 91 days or older, and parasite treatment no more than 4 days before boarding.",
    ],
    bring: [
      "ISO microchip number",
      "Both rabies certificates (inactivated product, dates, lot)",
      "Original FAVN report or a USDA-endorsed copy",
      "AQS notification and planned arrival airport",
      "Travel date after the 180-day wait",
    ],
    returnNote:
      "Japan is not on CDC’s April 15, 2026 high-risk list. Still check CDC’s Dog Importation Navigator before a dog returns to the United States.",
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
