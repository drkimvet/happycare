import Link from "next/link";
import { CheckoutForm } from "@/components/CheckoutForm";
import { getService, stripeConfigured } from "@/lib/catalog";

export const dynamic = "force-dynamic";

export default function PayPage() {
  const service = getService("invoice")!;
  return (
    <main className="mx-auto w-full max-w-xl px-5 py-12">
      <Link href="/" className="text-sm text-muted">
        ← All services
      </Link>
      <h1 className="mt-4 text-4xl">{service.name}</h1>
      <p className="mt-4 leading-7 text-muted">{service.blurb}</p>
      <div className="mt-8">
        <CheckoutForm service={service} sample={!stripeConfigured()} />
      </div>
    </main>
  );
}
