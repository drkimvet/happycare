import Link from "next/link";
import { PRACTICE } from "@/lib/catalog";

export function SiteHeader() {
  return (
    <header className="border-b border-line">
      <div className="mx-auto flex max-w-5xl items-center justify-between gap-4 px-5 py-4">
        <Link href="/" className="font-serif text-xl tracking-tight text-ink">
          {PRACTICE.name}
        </Link>
        <nav className="flex flex-wrap items-center justify-end gap-x-5 gap-y-2 text-sm text-muted">
          <a href={PRACTICE.tel}>{PRACTICE.phoneDisplay}</a>
          <Link href="/#travel">USDA travel</Link>
          <Link href="/book/usda-certificate">Book</Link>
          <Link href="/pay">Pay</Link>
        </nav>
      </div>
    </header>
  );
}
