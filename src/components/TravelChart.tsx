import Link from "next/link";
import { formatUsd } from "@/lib/catalog";
import {
  DESTINATIONS,
  TRAVEL_AS_OF,
  requirementLabel,
  type Destination,
  type Requirement,
} from "@/lib/destinations";

function Badge({ value }: { value: Requirement }) {
  const tone =
    value === "yes"
      ? "bg-[#f3e0d8] text-clay"
      : value === "no"
        ? "bg-paper-2 text-muted"
        : value === "recommended"
          ? "bg-paper-2 text-moss"
          : "bg-[#dce8df] text-moss";
  return (
    <span
      className={`inline-flex rounded-full px-2 py-0.5 text-[11px] font-semibold tracking-wide uppercase ${tone}`}
    >
      {requirementLabel(value)}
    </span>
  );
}

function aphisLine(item: Destination): string {
  if (item.aphisCents == null) return "No APHIS fee";
  return `APHIS ${formatUsd(item.aphisCents)}`;
}

function DestinationCard({ item }: { item: Destination }) {
  return (
    <article className="flex flex-col rounded-xl border border-line bg-card p-5">
      <div className="flex items-start justify-between gap-3">
        <div>
          <h3 className="text-2xl">{item.name}</h3>
          <p className="mt-1 text-xs uppercase tracking-[0.14em] text-muted">{item.region}</p>
        </div>
        <p className="font-serif text-2xl">{formatUsd(item.happyCareCents)}</p>
      </div>
      <dl className="mt-4 grid grid-cols-2 gap-3 text-sm">
        <div>
          <dt className="text-xs uppercase tracking-[0.12em] text-muted">Dewormer</dt>
          <dd className="mt-1">
            <Badge value={item.dewormer} />
          </dd>
        </div>
        <div>
          <dt className="text-xs uppercase tracking-[0.12em] text-muted">Rabies titer</dt>
          <dd className="mt-1">
            <Badge value={item.titer} />
          </dd>
        </div>
      </dl>
      <p className="mt-3 text-sm leading-6 text-muted">
        <span className="font-semibold text-ink">Clock: {item.clock}.</span> {item.timeline}
      </p>
      <p className="mt-2 text-sm leading-6 text-muted">{item.dewormerDetail}</p>
      <p className="mt-2 text-sm leading-6 text-muted">{item.titerDetail}</p>
      <p className="mt-3 text-sm leading-6">
        {item.vehcs} {aphisLine(item)}.
      </p>
      <Link
        className="btn btn-primary mt-5"
        href={`/book/usda-certificate?to=${item.slug}`}
      >
        Book {item.name}
      </Link>
    </article>
  );
}

export function TravelChart() {
  return (
    <section id="travel" className="mt-16">
      <p className="text-sm font-semibold uppercase tracking-[0.18em] text-moss">
        USDA · VEHCS
      </p>
      <h2 className="mt-2 text-3xl">Destination fees and requirements</h2>
      <p className="mt-3 max-w-3xl text-sm leading-7 text-muted">
        The Happy Care fee is the exam, treatments given at the visit, and the certificate issued
        in USDA VEHCS. APHIS endorsement and Kansas State FAVN lab fees are extra. Rules are
        those APHIS published as of {TRAVEL_AS_OF}; they change, so Dr. Kim checks the live
        destination page before she signs.
      </p>

      <div className="mt-6 hidden overflow-x-auto rounded-xl border border-line bg-card lg:block">
        <table className="w-full min-w-[68rem] border-collapse text-left text-sm">
          <thead className="bg-paper-2 text-xs uppercase tracking-[0.12em] text-muted">
            <tr>
              <th className="whitespace-nowrap px-4 py-3 font-semibold">Country</th>
              <th className="whitespace-nowrap px-4 py-3 font-semibold">Happy Care</th>
              <th className="px-4 py-3 font-semibold">Dewormer</th>
              <th className="whitespace-nowrap px-4 py-3 font-semibold">Rabies titer</th>
              <th className="px-4 py-3 font-semibold">Timeline</th>
              <th className="px-4 py-3 font-semibold">VEHCS</th>
              <th className="px-4 py-3 font-semibold">
                <span className="sr-only">Book</span>
              </th>
            </tr>
          </thead>
          <tbody>
            {DESTINATIONS.map((item) => (
              <tr key={item.slug} className="border-t border-line align-top">
                <td className="px-4 py-4">
                  <p className="font-semibold">{item.name}</p>
                  <p className="mt-1 text-xs text-muted">{item.region}</p>
                </td>
                <td className="whitespace-nowrap px-4 py-4">
                  <p className="font-serif text-xl">{formatUsd(item.happyCareCents)}</p>
                  <p className="mt-1 text-xs text-muted">{aphisLine(item)}</p>
                </td>
                <td className="px-4 py-4">
                  <Badge value={item.dewormer} />
                  <p className="mt-2 leading-6 text-muted">{item.dewormerDetail}</p>
                </td>
                <td className="px-4 py-4">
                  <Badge value={item.titer} />
                  <p className="mt-2 leading-6 text-muted">{item.titerDetail}</p>
                </td>
                <td className="px-4 py-4">
                  <p className="font-semibold">{item.clock}</p>
                  <p className="mt-2 leading-6 text-muted">{item.timeline}</p>
                </td>
                <td className="px-4 py-4 leading-6 text-muted">{item.vehcs}</td>
                <td className="px-4 py-4">
                  <Link
                    className="btn btn-ghost whitespace-nowrap px-4 py-2 text-sm"
                    href={`/book/usda-certificate?to=${item.slug}`}
                  >
                    Book
                  </Link>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <div className="mt-6 grid gap-4 lg:hidden">
        {DESTINATIONS.map((item) => (
          <DestinationCard key={item.slug} item={item} />
        ))}
      </div>

      <p className="mt-4 text-xs leading-6 text-muted">
        Puerto Rico is an interstate health certificate, not a VEHCS export. Germany needs APHIS
        ink endorsement (mail-back). Japan is the FAVN titer route: 180 days after the blood
        draw before arrival. Fees shown are Happy Care professional fees, not a government quote.
      </p>
    </section>
  );
}
