import { PRACTICE } from "@/lib/catalog";

export function SiteFooter() {
  return (
    <footer className="mt-auto border-t border-line">
      <div className="mx-auto max-w-5xl px-5 py-10 text-sm leading-6 text-muted">
        <p>
          {PRACTICE.name} is the house-call practice of {PRACTICE.doctor}. New York license{" "}
          {PRACTICE.nyLicense}. New Jersey license {PRACTICE.njLicense}. USDA APHIS Category II{" "}
          {PRACTICE.usda}, through {PRACTICE.usdaThrough}.
        </p>
        <p className="mt-3">
          This is not an emergency hospital and not a 24-hour line. If your pet is in crisis, go
          to the nearest emergency clinic. Paying here requests a visit; a veterinarian-client-patient
          relationship starts only after Dr. Kim accepts the case. If a slot cannot be held, the
          payment is refunded in full.
        </p>
      </div>
    </footer>
  );
}
