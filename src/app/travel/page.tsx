import Link from "next/link";
import { formatUsd } from "@/lib/catalog";
import { DESTINATIONS, TRAVEL_AS_OF } from "@/lib/destinations";
import { APHIS_FEE, USDA } from "@/lib/usda";

export const dynamic = "force-dynamic";

export default function TravelGuidePage() {
  return (
    <main className="mx-auto w-full max-w-3xl px-5 py-12">
      <p className="text-sm font-semibold uppercase tracking-[0.18em] text-moss">
        Client instructions
      </p>
      <h1 className="mt-2 text-4xl">USDA pet travel, in order</h1>
      <p className="mt-4 text-lg leading-8 text-muted">
        Destination countries set the rules. USDA APHIS publishes them and endorses the
        certificate. Each country sheet is built from the posted health-certificate PDF — the
        entry statements Dr. Kim files in VEHCS — not from a web summary. Always re-read the
        APHIS page and the form before you fly; they change without notice.
      </p>
      <p className="mt-3 text-sm text-muted">
        Happy Care summary as of {TRAVEL_AS_OF}. Official text:{" "}
        <a className="text-ink underline" href={USDA.export} target="_blank" rel="noreferrer">
          APHIS — take a pet from the United States
        </a>
        .
      </p>

      <section className="mt-10">
        <h2 className="text-2xl">What you do</h2>
        <ol className="mt-4 list-decimal space-y-3 pl-5 leading-7">
          <li>
            Pick the country below and read its steps. If you transit another country and leave
            the airport, those rules apply too (
            <a className="underline" href={USDA.export} target="_blank" rel="noreferrer">
              APHIS export
            </a>
            ).
          </li>
          <li>
            Book online. Enter owner, address, pet, microchip, rabies, titer if Japan, and travel
            date. Do not dictate this on the phone.
          </li>
          <li>
            Bring vaccine records to the house call. Dr. Kim examines the animal, gives timed
            treatments, and files in USDA VEHCS (Veterinary Export Health Certification System).
          </li>
          <li>
            APHIS endorses the certificate. Digital countries: you print the PDF. Germany: APHIS
            ink-signs and mails the original. A paper copy must travel with the animal.
          </li>
          <li>
            Pay APHIS the endorsement fee in VEHCS (not the Happy Care fee).{" "}
            <a className="underline" href={USDA.endorse} target="_blank" rel="noreferrer">
              Current APHIS fees
            </a>
            : {formatUsd(APHIS_FEE.noTestsCents)} with no lab tests,{" "}
            {formatUsd(APHIS_FEE.oneTwoTestsCents)} with 1–2 tests (Japan FAVN). Vaccines are not
            tests. No APHIS fee for ADA service dogs. Schedule as of {APHIS_FEE.asOf}.
          </li>
          <li>Confirm airline crate and cabin rules separately. APHIS does not set those.</li>
        </ol>
      </section>

      <section className="mt-10">
        <h2 className="text-2xl">Who this covers</h2>
        <p className="mt-3 leading-7 text-muted">
          Happy Care sees dogs and cats owned as pets, not for resale or research, in New York and
          New Jersey. APHIS uses a narrower “pet” list for export; livestock and poultry birds are
          not pets. This is not an emergency hospital.
        </p>
      </section>

      <section className="mt-10">
        <h2 className="text-2xl">Coming home with a dog</h2>
        <p className="mt-3 leading-7 text-muted">
          CDC, not APHIS, is the authority for dogs entering or returning to the United States.
          The Dominican Republic and Brazil are on CDC’s high-risk list (updated April 15, 2026).
          For a U.S.-vaccinated dog that will be in a high-risk country, a USDA-accredited
          veterinarian must submit{" "}
          <a className="underline" href={USDA.cdcUsVaccinated} target="_blank" rel="noreferrer">
            CDC’s Certification of U.S.-Issued Rabies Vaccination
          </a>{" "}
          <span className="text-ink">before the dog leaves</span>. It cannot be issued after
          departure.
        </p>
        <p className="mt-3 text-sm">
          <a className="underline" href={USDA.cdcDogs} target="_blank" rel="noreferrer">
            CDC: bringing a dog into the U.S.
          </a>
          {" · "}
          <a className="underline" href={USDA.cdcHighRisk} target="_blank" rel="noreferrer">
            CDC high-risk countries
          </a>
        </p>
      </section>

      <section className="mt-10">
        <h2 className="text-2xl">Countries we file often</h2>
        <ul className="mt-4 divide-y divide-line rounded-xl border border-line bg-card">
          {DESTINATIONS.map((item) => (
            <li key={item.slug} className="flex flex-wrap items-center justify-between gap-3 px-4 py-3">
              <div>
                <Link className="font-semibold" href={`/travel/${item.slug}`}>
                  {item.name}
                </Link>
                <p className="text-sm text-muted">
                  {item.clock} · {formatUsd(item.happyCareCents)}
                </p>
              </div>
              <Link className="text-sm text-moss" href={`/book/usda-certificate?to=${item.slug}`}>
                Book
              </Link>
            </li>
          ))}
        </ul>
      </section>

      <p className="mt-10 text-sm leading-6 text-muted">
        Process overview:{" "}
        <a className="underline" href={USDA.process} target="_blank" rel="noreferrer">
          APHIS pet travel process
        </a>
        . Interstate (Puerto Rico):{" "}
        <a className="underline" href={USDA.interstate} target="_blank" rel="noreferrer">
          state-to-state
        </a>
        . Questions on endorsement: askvets@usda.gov.
      </p>
    </main>
  );
}
