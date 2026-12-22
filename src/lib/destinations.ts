import { USDA } from "./usda";

export type Requirement = "yes" | "no" | "timed" | "recommended";

export type CertificateForm = {
  title: string;
  /** USDA APHIS or PRDA posted file. */
  official: string;
  /** Copy served from this site. */
  file: string;
};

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
  /** ISO microchip required on the posted certificate. */
  chipRequired: boolean;
  timeline: string;
  clock: string;
  notes: string;
  source: string;
  aphisUpdated: string;
  forms: CertificateForm[];
  /** Certification / entry lines taken from the posted form, not the HTML summary. */
  entries: string[];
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
    dewormerDetail:
      "PRDA: treatment for external parasites within 72 hours of entry, written on the health certificate.",
    titer: "no",
    titerDetail: "Not required.",
    chipRequired: false,
    timeline: "Exam and external-parasite treatment in the 72 hours before entry. Certificate valid 30 days from the inspection date.",
    clock: "72 hours",
    notes:
      "Dogs and cats do not need a PRDA import permit. Over 4 months: rabies within 6 months, plus a rabies certificate. ID is a microchip or a collar with a metallic tag. This is not a standard USDA export form — NY/NJ interstate CVI is accepted.",
    source: USDA.interstate,
    aphisUpdated: "November 11, 2024 (PRDA State Regulations)",
    forms: [
      {
        title: "PRDA State Regulations — dogs and cats (Nov 11, 2024)",
        official: USDA.puertoRicoPrda,
        file: "/forms/puerto-rico-prda.pdf",
      },
    ],
    entries: [
      "Dogs and cats do not need a PRDA import permit for interstate movement.",
      "Official health certificate stating the animal did not originate from an area quarantined for rabies.",
      "Official certificate of veterinary inspection signed by an accredited veterinarian in the state or territory of origin, valid for 30 days from the inspection date. Each origin state may use a different interstate CVI (Global Vet-Link and AGview are approved).",
      "Dogs and cats over four months of age must be vaccinated against rabies within six months prior to the date of shipment, properly identified, and accompanied by a rabies vaccination certificate.",
      "Treatment for external parasites within 72 hours prior to entry, and so stated on the health certificate by the accredited veterinarian.",
      "Official individual identification: microchip or a collar with metallic ID tag.",
    ],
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
      "Microchip number or metallic ID tag",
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
    vehcs:
      "Issue and digital endorsement in VEHCS. Print the endorsed PDF. The form is valid 10 days after issuance.",
    dewormer: "no",
    dewormerDetail:
      "Not on the APHIS Dominican Republic certificate (NL 0724). The form certifies rabies only.",
    titer: "no",
    titerDetail: "Not required to enter the D.R.",
    chipRequired: false,
    timeline:
      "First rabies: wait 30 days before departure. Certificate valid 10 days after APHIS issuance. Consulate endorsement is not required for personal dogs or cats.",
    clock: "10-day certificate + rabies wait",
    notes:
      "APHIS page last modified July 30, 2025. If the animal is 12 weeks or older it must be rabies-vaccinated and 30 days must have elapsed before travel. Statement 3 on the form is for animals too young to vaccinate. Commercial shipments need a Dirección General de Ganadería import permit.",
    source: USDA.dominicanRepublic,
    aphisUpdated: "July 30, 2025",
    forms: [
      {
        title: "APHIS health certificate — dogs and cats to the Dominican Republic (NL 0724)",
        official: USDA.dominicanRepublicForm,
        file: "/forms/dominican-republic-dog-cat.pdf",
      },
    ],
    entries: [
      "Identification: ID or name, breed, sex, age, and date of the most recent rabies vaccination (mm/dd/yyyy).",
      "1. The animal(s) was/were vaccinated against rabies.",
      "2. The vaccination is current according to the vaccine period of validity, and in the case of first-time vaccination, was given at least 30 days prior to departure.",
      "3. The veterinarian may certify the failure to implement the rabies vaccine because of insufficient age according to the vaccination schedule for the species.",
      "This certificate is valid for 10 days after issuance.",
      "Consulate endorsement is not required for personal dogs or cats.",
      "For commercial exportation of dogs and cats, an import permit from the General Directorate of Livestock of the Dominican Republic is required.",
    ],
    steps: [
      "Book online. Enter owner, pet, microchip if present, rabies dates, and travel date.",
      "If the animal is 12 weeks or older, it must be vaccinated against rabies and 30 days must pass before travel. Younger animals use statement 3 on the certificate.",
      "Dr. Kim examines the animal and completes the APHIS Dominican Republic certificate in VEHCS. The posted form has no parasite-treatment table.",
      "APHIS digitally endorses it. Print the PDF. A paper copy must travel with the animal. The certificate is valid 10 days after issuance.",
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
    vehcs: "Issue and digital endorsement in VEHCS. Certificate valid 60 days from the day it is issued.",
    dewormer: "timed",
    dewormerDetail:
      "Broad-spectrum internal and external treatment within 15 days before the date of issue, named on the certificate (product, manufacturer, active ingredient, date).",
    titer: "no",
    titerDetail: "Not required.",
    chipRequired: false,
    timeline:
      "Primary rabies at least 21 days before departure (or under 90 days old, unvaccinated, no urban rabies on the property in 90 days). Parasite treatment within 15 days before issue. Exam within 10 days before issue. Certificate valid 60 days from issuance and must still be valid on arrival.",
    clock: "15 days + 60-day certificate",
    notes:
      "APHIS page last modified July 23, 2026. Microchip number and date of application are optional on the form. The certificate is also valid for transit into MERCOSUR party countries while the certificate and rabies vaccination remain valid.",
    source: USDA.brazil,
    aphisUpdated: "July 23, 2026",
    forms: [
      {
        title: "APHIS international health certificate — dogs and cats to Brazil (NL 0325)",
        official: USDA.brazilForm,
        file: "/forms/brazil-dogs-cats.pdf",
      },
    ],
    entries: [
      "Identification: name, breed, sex, pelage/color, date of birth, microchip number and date of application (optional), microchip location (optional).",
      "1A. Vaccinated against rabies. In the case of a primary vaccination, vaccination must occur at least 21 days before departure.",
      "1B. Or: less than 90 days old at issuance, not vaccinated against rabies, and has not been on any property where urban rabies was reported in the last 90 days.",
      "2. Submitted within 15 days prior to the date of issue to a broad-spectrum treatment against internal and external parasites with products authorized for use in the United States. Internal and external products are listed separately (date, manufacturer, trade name, active ingredient).",
      "5. Examined on the date in Field 14, showing no clinical signs of infectious or parasitic diseases, fit for transport, and that examination date is within 10 days prior to the date of issue.",
      "This International Veterinary Certificate is valid for 60 days from the date of issuance and must be valid at the time of arrival in Brazil.",
      "Valid to transit into MERCOSUR party countries, observing the certificate and rabies vaccination expiration dates.",
    ],
    steps: [
      "Book online with owner, pet, rabies, and travel date.",
      "If this is a first rabies dose, wait at least 21 days before departure. Animals under 90 days old may use statement 1B instead.",
      "Dr. Kim gives broad-spectrum internal and external parasite treatment within 15 days before she issues the certificate, examines the animal within 10 days before issue, and signs the APHIS Brazil certificate in VEHCS.",
      "APHIS digitally endorses it. Print the PDF. The paper copy travels with the animal.",
      "Arrive in Brazil while the 60-day certificate is still valid.",
      "Dogs and cats only on this form. Other species often need a MAPA import authorization in Brazil.",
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
    vehcs:
      "Issue and digital endorsement in VEHCS. Print the endorsed PDF. The form is valid 10 days after issuance (plus up to 5 days for the journey).",
    dewormer: "timed",
    dewormerDetail:
      "Broad-spectrum internal and external antiparasitics, 5 to 30 days before entering Chile, with the dates written on the certificate.",
    titer: "no",
    titerDetail: "Not required.",
    chipRequired: false,
    timeline:
      "Primary rabies at least 21 days before entering Chile. Deworm 5–30 days before entry. Exam within 10 days before departure. Certificate valid 10 days after issuance (plus up to 5 days for the journey).",
    clock: "10-day certificate",
    notes:
      "APHIS page last modified August 20, 2025. Microchip/tattoo is listed as alternative ID and is not required on the form. Consulate endorsement is not required for personal dogs or cats. Chile may place the animal under official observation for at least 30 days after arrival. If the pet is too young for rabies, contact Chilean animal-health officials before you book.",
    source: USDA.chile,
    aphisUpdated: "August 20, 2025",
    forms: [
      {
        title: "APHIS veterinary health certificate — pet dogs and cats to Chile (NL 1124)",
        official: USDA.chileForm,
        file: "/forms/chile-dog-cat.pdf",
      },
    ],
    entries: [
      "Identification: name, breed, sex, age, weight, and alternative ID (microchip/tattoo) — the form marks microchip as not required.",
      "1. Examined within 10 days prior to departure by an accredited veterinarian and found free of any clinical signs of infectious diseases or parasites.",
      "2. Primary-vaccinated animals, regardless of age, must be immunized at least 21 days before entering Chile. Primary-vaccinated means first dose or a dose given after the previous vaccine expired.",
      "3. Animals that are not primary-vaccinated must certify that their vaccination plan is valid under the competent health authority of the country of origin; otherwise they are treated as primary-vaccinated.",
      "4. Treated within 5 and 30 days prior to entering Chile with broad-spectrum antiparasitics for external and internal use, approved by the official health authority of the country of origin. The date of deworming must be indicated on the export veterinary certificate.",
      "This certificate is valid for 10 days after issuance, with a maximum extension of 5 days according to the conditions of the journey.",
    ],
    steps: [
      "Read the APHIS Chile page and the posted International Health Certificate PDF. Those documents are the rules.",
      "Book online. Have a current rabies vaccine when the animal is old enough. A microchip is optional on this form.",
      "Schedule parasite treatment so it falls 5 to 30 days before the animal enters Chile, not merely before the exam.",
      "Dr. Kim completes the APHIS Chile certificate (identification, rabies table, endo- and ectoparasite table, exam) and submits it in VEHCS for digital endorsement.",
      "Print the endorsed PDF. Consulate legalization is not required for personal dogs or cats. Fly while the 10-day certificate is valid.",
      "Chile may place the animal under official observation for at least 30 days after arrival.",
    ],
    bring: ["Rabies certificate", "Travel date that fits the 5–30 day dewormer window and the 10-day certificate", "Microchip number if implanted"],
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
    vehcs:
      "Issue in VEHCS on the EU 2026/131 non-commercial with-treatment certificate. APHIS ink-signs and embosses. Mail-back. Form Notes (b): valid 10 days from APHIS endorsement until EU entry checks.",
    dewormer: "yes",
    dewormerDetail:
      "Happy Care records praziquantel on EU certificate II.4 (with-treatment form). EU law times that dose 24–120 hours before Finland, Ireland, Malta, Norway, or the UK; Dr. Kim still files the treated certificate for Germany.",
    titer: "no",
    titerDetail: "Not required from the United States (listed third country). FAVN is only if the dog comes from or transits an unlisted country.",
    chipRequired: true,
    timeline:
      "ISO chip before rabies. Primary rabies: wait 21 days (some labels 30). Booster with no lapse: may travel the same day. Form Notes (b): 10 days from APHIS endorsement until EU entry checks (sea journey extra), then 6 months for further EU movement. New EU forms from October 2026.",
    clock: "10-day EU certificate",
    notes:
      "Nobivac NXT Rabies does not meet EU or UK entry (U.S. approval November 2, 2026). Nobivac 1 and Nobivac 3 do. New non-commercial EU certificates took effect October 1, 2026 (EU 2026/131 and EU 2026/848). The APHIS Germany HTML page still says the non-commercial certificate is valid 30 days; the posted form Notes (b) say 10 days from endorsement until EU entry checks. Happy Care follows the form.",
    source: USDA.germany,
    aphisUpdated: "September 2, 2026",
    forms: [
      {
        title: "EU non-commercial health certificate — with Echinococcus treatment (EN 2026_TREATED)",
        official: USDA.euWithTreatment,
        file: "/forms/eu-hc-non-commercial-with-treatment.pdf",
      },
      {
        title: "EU non-commercial health certificate — without treatment (APHIS Germany-only option)",
        official: USDA.euWithoutTreatment,
        file: "/forms/eu-hc-non-commercial-without-treatment.pdf",
      },
      {
        title: "APHIS guidance for the EU non-commercial certificate",
        official: USDA.euGuidance,
        file: "/forms/eu-hc-non-commercial-guidance.pdf",
      },
    ],
    entries: [
      "II.2. The animals show no disease symptoms and are fit for the non-commercial movement on the date entered.",
      "II.3. At least 12 weeks old at rabies vaccination, and at least 21 days have elapsed since completion of the primary anti-rabies vaccination under EU 2020/688 Annex VII Part I; any subsequent revaccination was within the validity of the preceding vaccination.",
      "II.3.1. From a third country listed in Annex II to EU 2026/636 (the United States is listed), rabies details in the table. A rabies antibody titration test is the other option, used only if the animal comes from or transits an unlisted country.",
      "II.4 either: destined for a Member State or zone with Echinococcus multilocularis disease-free status and have been treated against Echinococcus multilocularis; details of the treatment in the table. Happy Care uses this line and records praziquantel for Germany.",
      "II.4 or: have not been treated against Echinococcus multilocularis. APHIS guidance: keep this line, and line out “have been treated,” when Germany is the only destination and the dog is not going to Finland, Ireland, Malta, Norway, or the UK.",
      "Treatment against Echinococcus multilocularis (certificate note 12): administered by a veterinarian not more than 120 hours and not less than 24 hours before scheduled entry into an Echinococcus-free Member State, using an approved product with the appropriate dose of praziquantel (or proven equivalent). Norway: praziquantel or epsiprantel.",
      "Notes (b): valid for 10 days from the date of issue by the official veterinarian, or — for an authorised veterinarian — the date of endorsement by the competent authority, until documentary and identity checks at the designated travellers’ point of entry into the Union. Sea transport extends that 10 days by the duration of the sea journey. After those entry checks, valid 6 months for further movement into other Member States, or until rabies vaccination expires, whichever is earlier.",
      "Owner or designated-person declaration (II.5) must travel with the certificate.",
    ],
    steps: [
      "Confirm the pet will travel as non-commercial (owner or a designated person on the same movement, five or fewer pets) or commercial (unaccompanied, six or more, or change of owner). The certificate type is different.",
      "Implant an ISO 11784/11785 microchip before the rabies vaccine used for travel. The veterinarian must scan the chip before every rabies dose. Vaccines given before the chip do not count for the EU.",
      "Do not use Nobivac NXT Rabies. Use Nobivac 1 or Nobivac 3, or another product that meets EU 2020/688 Annex VII Part I.",
      "Primary rabies: wait at least 21 days, or the manufacturer’s immunity period if longer (some labels 30 days). A U.S. primary is valid 1 year even if the product is labeled 3 years. A booster given with no lapse needs no extra wait. Bring every rabies certificate that shows no gap.",
      "From October 1, 2026, APHIS requires the new EU non-commercial health certificate (EU 2026/131). Happy Care uses the with-treatment form. Dr. Kim gives praziquantel and records product, manufacturer, date, and time in the II.4 table, then issues the certificate in VEHCS.",
      "APHIS ink-signs and embosses. You provide a prepaid return label. The endorsed paper copy travels with the animal. Time the exam and endorsement so EU entry falls inside the form’s 10-day window from APHIS endorsement (plus sea time if you sail).",
      "Commercial movement: exam within 48 hours of leaving the United States.",
      "The owner or designated person signs the declaration page. Keep it with the certificate.",
      "If the dog later enters Finland, Ireland, Malta, Northern Ireland, or Norway, EU law still requires praziquantel 24–120 hours before that border. A U.S. dose recorded for Germany does not replace an EU veterinarian’s timed dose at that later border unless the timing still fits.",
    ],
    bring: [
      "ISO microchip number",
      "Every rabies certificate since the primary after the chip (no lapse)",
      "Flight that matches owner travel (non-commercial) or cargo details (commercial)",
      "Prepaid mailer if you need the ink-endorsed original back quickly",
    ],
    returnNote:
      "Germany is not on CDC’s April 15, 2026 high-risk list. Still use CDC’s Dog Importation Navigator before a dog returns. If you later take the dog to Finland, Ireland, Malta, Northern Ireland, or Norway, an EU veterinarian must give praziquantel 1–5 days before that entry unless the dose already on the certificate still falls in that window.",
  },
  {
    slug: "japan",
    name: "Japan",
    region: "East Asia",
    happyCareCents: 29500,
    aphisCents: 16000,
    aphisNote: "APHIS $160 when the FAVN titer is a lab test on the certificate (1–2 tests). Digital endorsement for dogs and cats.",
    vehcs: "Issue in VEHCS after the 180-day wait is complete. Digital endorsement. Print the endorsed PDF. Happy Care uses Form AC.",
    dewormer: "recommended",
    dewormerDetail:
      "Not on Form AC. Japan AQS / APHIS recommend nematode and tapeworm treatment, plus flea/mite treatment, no more than 4 days before boarding.",
    titer: "yes",
    titerDetail:
      "Form AC rabies serological test: ≥ 0.5 IU/ml at Kansas State or the DOD rabies lab (MAFF-approved). Then wait 180 days from the blood draw before arrival. Titer valid 2 years from sampling.",
    chipRequired: true,
    timeline:
      "ISO chip, then two inactivated or recombinant rabies vaccines ≥ 30 days apart, then FAVN, then 180 days. Notify Japan AQS at least 40 days before arrival. Form AC clinical inspection immediately before embarkation (within 10 days is acceptable).",
    clock: "7+ months",
    notes:
      "APHIS page last modified December 1, 2026. Live-virus and RNA rabies vaccines are not accepted. Form AC (or Form A plus Form C / 7001) is endorsed by APHIS. Happy Care’s fee covers the titer draw, records, and the later VEHCS certificate. Kansas State bills its own lab fee.",
    source: USDA.japan,
    aphisUpdated: "December 1, 2026",
    forms: [
      {
        title: "Japan Form AC — dogs and cats from a non-designated region",
        official: USDA.japanFormAc,
        file: "/forms/japan-ac-form.pdf",
      },
      {
        title: "Japan Form A — exporter declaration (alternate route with Form C / 7001)",
        official: USDA.japanFormA,
        file: "/forms/japan-form-A.pdf",
      },
      {
        title: "APHIS flowchart — import from U.S. states other than Hawaii and Guam",
        official: USDA.japanFlowchart,
        file: "/forms/japan-flowchart.pdf",
      },
    ],
    entries: [
      "Form AC identification: species, breed, name, sex, date of birth or age, color, use, microchip number (required), date of identification.",
      "Rabies vaccination table: inactivated or recombinant vaccine produced in accordance with OIE standard; date, effective period, product and manufacturer. Live-virus and RNA vaccines are not permitted (APHIS Japan page).",
      "Rabies serological test: date of blood drawing, antibody titer (IU/ml), designated laboratory name and country.",
      "Clinical inspection by veterinarian: immediately before embarkation (inspection within 10 days is acceptable). The veterinarian has read the microchip and confirmed the number. The animal has shown no clinical signs of rabies (and leptospirosis only for dogs).",
      "Endorsement by official government veterinarian (APHIS) that the details are true and correct.",
      "APHIS / AQS recommended, not on Form AC: DHPP-type vaccines for dogs and FVRCP for cats 30 days before arrival if 91 days or older; external and internal parasite treatment no more than 4 days before boarding.",
    ],
    steps: [
      "Start 7 or more months before arrival. Book the titer visit first, then the certificate visit after the wait.",
      "Implant an ISO 11784/11785 microchip on or before the first rabies vaccine (the chip day may be the same day as the first dose).",
      "Give two inactivated rabies vaccines at least 30 days apart after the chip. The animal must be at least 91 days old at the first dose. Live-virus and RNA vaccines are not accepted.",
      "Draw FAVN blood on or after the second vaccine, at Kansas State or the DOD laboratory. Result must be ≥ 0.5 IU/ml. The result is valid 2 years from the sample date.",
      "Wait 180 days from the blood draw before the animal arrives in Japan. Arrival earlier means quarantine in Japan for the remaining days.",
      "Notify Japan Animal Quarantine Service at least 40 days before arrival (dog or cat import notification).",
      "After the wait, Dr. Kim examines the animal within 10 days of embarkation (dogs: free of clinical rabies and leptospirosis), completes Japan Form AC in VEHCS, and APHIS digitally endorses it. Print the PDF.",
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

export const FORM_FILES = DESTINATIONS.flatMap((item) => item.forms.map((form) => form.file));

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
