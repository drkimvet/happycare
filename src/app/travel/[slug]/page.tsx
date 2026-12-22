import Link from "next/link";
import { notFound } from "next/navigation";
import { formatUsd, PRACTICE } from "@/lib/catalog";
import { DESTINATIONS, getDestination, requirementLabel } from "@/lib/destinations";
import { USDA } from "@/lib/usda";

export const dynamic = "force-dynamic";

export function generateStaticParams() {
  return DESTINATIONS.map((item) => ({ slug: item.slug }));
}

export default async function CountryRulesPage({
  params,
}: {
  params: Promise<{ slug: string }>;
}) {
  const { slug } = await params;
  const dest = getDestination(slug);
  if (!dest) notFound();

  return (
    <main className="mx-auto w-full max-w-3xl px-5 py-12">
      <Link href="/travel" className="text-sm text-muted">
        ← All USDA instructions
      </Link>
      <p className="mt-4 text-sm font-semibold uppercase tracking-[0.18em] text-moss">
        {dest.region}
      </p>
      <h1 className="mt-2 text-4xl">{dest.name}</h1>
      <p className="mt-3 text-lg text-moss">{formatUsd(dest.happyCareCents)} Happy Care</p>
      <p className="mt-2 text-sm text-muted">
        {dest.aphisNote} Source last modified {dest.aphisUpdated}.
      </p>

      <p className="mt-6 leading-7">
        This sheet is built from the posted certificate, not the HTML summary. Download the form,
        then read{" "}
        <a className="underline" href={dest.source} target="_blank" rel="noreferrer">
          APHIS: pet travel to {dest.name}
        </a>
        . Country rules can change without notice.
      </p>

      <dl className="mt-8 grid gap-4 sm:grid-cols-3">
        <div className="rounded-xl border border-line bg-card p-4">
          <dt className="text-xs uppercase tracking-[0.12em] text-muted">Dewormer</dt>
          <dd className="mt-2 font-semibold">{requirementLabel(dest.dewormer)}</dd>
          <p className="mt-2 text-sm leading-6 text-muted">{dest.dewormerDetail}</p>
        </div>
        <div className="rounded-xl border border-line bg-card p-4">
          <dt className="text-xs uppercase tracking-[0.12em] text-muted">Rabies titer</dt>
          <dd className="mt-2 font-semibold">{requirementLabel(dest.titer)}</dd>
          <p className="mt-2 text-sm leading-6 text-muted">{dest.titerDetail}</p>
        </div>
        <div className="rounded-xl border border-line bg-card p-4">
          <dt className="text-xs uppercase tracking-[0.12em] text-muted">Clock</dt>
          <dd className="mt-2 font-semibold">{dest.clock}</dd>
          <p className="mt-2 text-sm leading-6 text-muted">{dest.timeline}</p>
        </div>
      </dl>

      <section className="mt-10">
        <h2 className="text-2xl">Download the form</h2>
        <ul className="mt-4 space-y-3">
          {dest.forms.map((form) => (
            <li
              key={form.file}
              className="flex flex-wrap items-baseline justify-between gap-2 rounded-xl border border-line bg-card px-4 py-3"
            >
              <span className="text-sm leading-6">{form.title}</span>
              <span className="flex gap-3 text-sm">
                <a className="underline" href={form.file} download>
                  Download
                </a>
                <a className="text-muted underline" href={form.official} target="_blank" rel="noreferrer">
                  Official copy
                </a>
              </span>
            </li>
          ))}
        </ul>
      </section>

      <section className="mt-10">
        <h2 className="text-2xl">What the certificate certifies</h2>
        <ol className="mt-4 list-decimal space-y-3 pl-5 leading-7">
          {dest.entries.map((entry) => (
            <li key={entry}>{entry}</li>
          ))}
        </ol>
      </section>

      <section className="mt-10">
        <h2 className="text-2xl">Instructions</h2>
        <ol className="mt-4 list-decimal space-y-3 pl-5 leading-7">
          {dest.steps.map((step) => (
            <li key={step}>{step}</li>
          ))}
        </ol>
      </section>

      <section className="mt-10">
        <h2 className="text-2xl">Bring to the visit</h2>
        <ul className="mt-4 list-disc space-y-2 pl-5 leading-7">
          {dest.bring.map((item) => (
            <li key={item}>{item}</li>
          ))}
        </ul>
      </section>

      <section className="mt-10">
        <h2 className="text-2xl">VEHCS</h2>
        <p className="mt-3 leading-7 text-muted">{dest.vehcs}</p>
        <p className="mt-3 leading-7 text-muted">{dest.notes}</p>
      </section>

      <section className="mt-10">
        <h2 className="text-2xl">If the dog comes home</h2>
        <p className="mt-3 leading-7 text-muted">{dest.returnNote}</p>
        <p className="mt-3 text-sm">
          <a className="underline" href={USDA.cdcDogs} target="_blank" rel="noreferrer">
            CDC dog import
          </a>
        </p>
      </section>

      <div className="mt-10 flex flex-wrap gap-3">
        <Link className="btn btn-primary" href={`/book/usda-certificate?to=${dest.slug}`}>
          Book {dest.name}
        </Link>
        <a className="btn btn-ghost" href={PRACTICE.tel}>
          {PRACTICE.phoneDisplay}
        </a>
      </div>
    </main>
  );
}
