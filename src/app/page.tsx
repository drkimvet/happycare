import Link from "next/link";
import { TravelChart } from "@/components/TravelChart";
import { PRACTICE, SERVICES, listedPrice, stripeConfigured } from "@/lib/catalog";

export const dynamic = "force-dynamic";

export default function Home() {
  const live = stripeConfigured();
  const listed = SERVICES.filter((item) => item.slug !== "invoice");
  const invoice = SERVICES.find((item) => item.slug === "invoice")!;

  return (
    <main className="mx-auto w-full max-w-5xl px-5 py-12">
      <p className="text-sm font-semibold uppercase tracking-[0.18em] text-moss">
        {PRACTICE.region}
      </p>
      <h1 className="mt-3 max-w-xl text-4xl leading-tight sm:text-5xl">
        Veterinary care that comes to the home.
      </h1>
      <p className="mt-5 max-w-2xl text-lg leading-8 text-muted">
        {PRACTICE.doctor} sees dogs and cats for house calls, video consults, and USDA travel
        certificates. Pay here to request a visit. She confirms by email before the appointment is
        held.
      </p>
      {!live ? (
        <p className="mt-6 max-w-2xl rounded-md border border-line bg-paper-2 px-4 py-3 text-sm text-muted">
          Sample prices are shown. Card payments turn on after Stripe is connected in App Secrets.
        </p>
      ) : null}

      <section id="services" className="mt-12 grid gap-5 md:grid-cols-3">
        {listed.map((item) => (
          <article key={item.slug} className="flex flex-col rounded-xl border border-line bg-card p-6">
            <h2 className="text-2xl">{item.name}</h2>
            <p className="mt-2 text-sm leading-6 text-muted">{item.short}</p>
            <p className="mt-6 font-serif text-3xl">{listedPrice(item)}</p>
            <ul className="mt-4 flex-1 list-disc space-y-1 pl-5 text-sm text-muted">
              {item.includes.map((line) => (
                <li key={line}>{line}</li>
              ))}
            </ul>
            <Link className="btn btn-primary mt-6" href={`/book/${item.slug}`}>
              Book
            </Link>
          </article>
        ))}
      </section>

      <TravelChart />

      <section className="mt-8 rounded-xl border border-line bg-card p-6 sm:flex sm:items-center sm:justify-between sm:gap-8">
        <div>
          <h2 className="text-2xl">{invoice.name}</h2>
          <p className="mt-2 max-w-xl text-sm leading-6 text-muted">{invoice.blurb}</p>
        </div>
        <Link className="btn btn-ghost mt-5 sm:mt-0" href="/pay">
          Pay a balance
        </Link>
      </section>
    </main>
  );
}
