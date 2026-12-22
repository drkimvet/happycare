import Link from "next/link";

export default function NotFound() {
  return (
    <main className="mx-auto w-full max-w-xl px-5 py-16">
      <h1 className="text-4xl">Page not found</h1>
      <p className="mt-4 text-muted">That service is not on Happy Care.</p>
      <Link className="btn btn-ghost mt-8 inline-flex" href="/">
        Back to Happy Care
      </Link>
    </main>
  );
}
