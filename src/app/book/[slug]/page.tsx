import Link from "next/link";
import { notFound } from "next/navigation";
import { CheckoutForm } from "@/components/CheckoutForm";
import { PRACTICE, formatUsd, getService, listedPrice, stripeConfigured } from "@/lib/catalog";
import { getDestination } from "@/lib/destinations";

export const dynamic = "force-dynamic";

export default async function BookPage({
  params,
  searchParams,
}: {
  params: Promise<{ slug: string }>;
  searchParams: Promise<{ [key: string]: string | string[] | undefined }>;
}) {
  const { slug } = await params;
  const query = await searchParams;
  const service = getService(slug);
  if (!service || service.slug === "invoice") notFound();

  const usda = service.slug === "usda-certificate";
  const to = typeof query.to === "string" ? query.to : "";
  const dest = usda ? getDestination(to) : undefined;

  return (
    <main className="mx-auto w-full max-w-2xl px-5 py-12">
      <Link href={usda ? "/#travel" : "/"} className="text-sm text-muted">
        {usda ? "← Fees by country" : "← All services"}
      </Link>
      <h1 className="mt-4 text-4xl">
        {usda && dest ? `${service.name} · ${dest.name}` : service.name}
      </h1>
      <p className="mt-3 text-lg text-moss">
        {dest ? formatUsd(dest.happyCareCents) : listedPrice(service)}
      </p>
      <p className="mt-4 leading-7 text-muted">{service.blurb}</p>
      {usda ? (
        <p className="mt-3 text-sm leading-6 text-muted">
          {dest ? (
            <>
              <Link className="text-ink underline" href={`/travel/${dest.slug}`}>
                USDA instructions for {dest.name}
              </Link>
              .{" "}
            </>
          ) : (
            <>
              <Link className="text-ink underline" href="/travel">
                USDA instructions by country
              </Link>
              .{" "}
            </>
          )}
          Questions:{" "}
          <a className="text-ink" href={PRACTICE.tel}>
            {PRACTICE.phoneDisplay}
          </a>
          .
        </p>
      ) : null}
      <div className="mt-8">
        <CheckoutForm
          service={service}
          sample={!stripeConfigured()}
          initialDestination={dest?.slug ?? ""}
        />
      </div>
    </main>
  );
}
