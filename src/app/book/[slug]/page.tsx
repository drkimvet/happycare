import Link from "next/link";
import { notFound } from "next/navigation";
import { CheckoutForm } from "@/components/CheckoutForm";
import { getService, listedPrice, stripeConfigured } from "@/lib/catalog";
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
    <main className="mx-auto w-full max-w-xl px-5 py-12">
      <Link href={usda ? "/#travel" : "/"} className="text-sm text-muted">
        {usda ? "← Destination chart" : "← All services"}
      </Link>
      <h1 className="mt-4 text-4xl">{service.name}</h1>
      <p className="mt-3 text-lg text-moss">{listedPrice(service)}</p>
      <p className="mt-4 leading-7 text-muted">{service.blurb}</p>
      <div className="mt-8">
        {usda ? (
          <h2 className="mb-4 text-2xl">
            {dest ? `Book ${dest.name}` : "Choose a destination and book"}
          </h2>
        ) : null}
        <CheckoutForm
          service={service}
          sample={!stripeConfigured()}
          initialDestination={dest?.slug ?? ""}
        />
      </div>
    </main>
  );
}
