import Link from "next/link";
import { PRACTICE } from "@/lib/catalog";

export function SiteFooter() {
  return (
    <footer className="mt-auto border-t border-line">
      <div className="mx-auto max-w-5xl px-5 py-10 text-sm leading-6 text-muted">
        <p>
          {PRACTICE.name} · {PRACTICE.doctor} ·{" "}
          <a className="text-ink" href={PRACTICE.tel}>
            {PRACTICE.phoneDisplay}
          </a>
        </p>
        <p className="mt-3">
          New York license {PRACTICE.nyLicense}. New Jersey license {PRACTICE.njLicense}. USDA
          APHIS Category II {PRACTICE.usda}, through {PRACTICE.usdaThrough}.{" "}
          <Link className="text-ink" href="/travel">
            USDA rules
          </Link>
          . Book online; call only if you need to talk. This is not an emergency line. A
          veterinarian-client-patient relationship starts after Dr. Kim accepts the case.
        </p>
      </div>
    </footer>
  );
}
