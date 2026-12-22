import Link from "next/link";
import { notFound } from "next/navigation";
import { PrintButton } from "@/components/PrintButton";
import { formatUsd, getService, PRACTICE } from "@/lib/catalog";
import { sql } from "@/lib/db";
import { getDestination } from "@/lib/destinations";
import { parseStoredIntake, sexLabel } from "@/lib/intake";

export const dynamic = "force-dynamic";

type Row = {
  id: string;
  service: string;
  status: string;
  amount_cents: number;
  client_name: string;
  email: string;
  phone: string | null;
  zip: string | null;
  pet_name: string | null;
  species: string | null;
  preferred_date: string | null;
  notes: string | null;
  destination: string | null;
  intake: string | null;
};

function Line({ label, value }: { label: string; value: string }) {
  if (!value) return null;
  return (
    <div className="grid grid-cols-[8.5rem_1fr] gap-3 border-b border-line py-2 text-sm sm:grid-cols-[10rem_1fr]">
      <dt className="text-muted">{label}</dt>
      <dd>{value}</dd>
    </div>
  );
}

export default async function PacketPage({
  params,
  searchParams,
}: {
  params: Promise<{ id: string }>;
  searchParams: Promise<{ [key: string]: string | string[] | undefined }>;
}) {
  const { id } = await params;
  const query = await searchParams;
  const token = typeof query.t === "string" ? query.t : "";
  if (!/^[0-9a-f-]{36}$/i.test(id) || !/^[0-9a-f-]{36}$/i.test(token)) notFound();
  const rows = await sql<Row>(
    `select id, service, status, amount_cents, client_name, email, phone, zip,
            pet_name, species, preferred_date, notes, destination, intake
       from bookings where id = $1 and packet_token = $2 limit 1`,
    [id, token],
  );
  const booking = rows[0];
  if (!booking) notFound();

  const dest = getDestination(booking.destination ?? "");
  const intake = parseStoredIntake(booking.intake);
  const serviceName = getService(booking.service)?.name ?? booking.service;

  return (
    <main className="packet mx-auto w-full max-w-2xl px-5 py-12">
      <p className="text-sm font-semibold uppercase tracking-[0.18em] text-moss">
        VEHCS worksheet
      </p>
      <h1 className="mt-2 text-4xl">{booking.pet_name ?? "Pet"} · {dest?.name ?? serviceName}</h1>
      <p className="mt-3 text-sm leading-6 text-muted">
        {PRACTICE.doctor} files this in USDA VEHCS. It is not submitted from this site.
      </p>
      <p className="mt-2 text-sm">
        {serviceName} · {formatUsd(booking.amount_cents)} · {booking.status}
      </p>

      <section className="mt-8">
        <h2 className="text-2xl">Owner</h2>
        <dl className="mt-3">
          <Line label="Name" value={booking.client_name} />
          <Line label="Email" value={booking.email} />
          <Line label="Phone" value={booking.phone ?? ""} />
          <Line
            label="Address"
            value={[intake.street, intake.city, intake.state, booking.zip]
              .filter(Boolean)
              .join(", ")}
          />
        </dl>
      </section>

      <section className="mt-8">
        <h2 className="text-2xl">Animal</h2>
        <dl className="mt-3">
          <Line label="Name" value={booking.pet_name ?? ""} />
          <Line
            label="Species"
            value={booking.species ? booking.species[0].toUpperCase() + booking.species.slice(1) : ""}
          />
          <Line label="Breed" value={intake.breed} />
          <Line label="Sex" value={sexLabel(intake.sex)} />
          <Line label="Date of birth" value={intake.dateOfBirth} />
          <Line label="Color" value={intake.color} />
          <Line label="Microchip" value={intake.microchip} />
        </dl>
      </section>

      <section className="mt-8">
        <h2 className="text-2xl">Travel</h2>
        <dl className="mt-3">
          <Line label="Destination" value={dest?.name ?? booking.destination ?? ""} />
          <Line label="Travel date" value={intake.travelDate} />
          <Line label="Exam date" value={booking.preferred_date ?? ""} />
          <Line label="Consignee" value={intake.consignee} />
          <Line label="Clock" value={dest?.clock ?? ""} />
          <Line label="VEHCS" value={dest?.vehcs ?? ""} />
        </dl>
      </section>

      <section className="mt-8">
        <h2 className="text-2xl">Rabies and titer</h2>
        <dl className="mt-3">
          <Line label="Vaccine date" value={intake.rabiesDate} />
          <Line label="Product" value={intake.rabiesProduct} />
          <Line label="Expires" value={intake.rabiesExpires} />
          <Line label="FAVN date" value={intake.titerDate} />
          <Line label="FAVN lab" value={intake.titerLab} />
          <Line label="FAVN result" value={intake.titerResult} />
        </dl>
      </section>

      {booking.notes ? (
        <section className="mt-8">
          <h2 className="text-2xl">Notes</h2>
          <p className="mt-3 whitespace-pre-wrap text-sm leading-6">{booking.notes}</p>
        </section>
      ) : null}

      <div className="mt-10 flex flex-wrap gap-3 print:hidden">
        <PrintButton />
        <Link className="btn btn-ghost" href="/">
          Back to Happy Care
        </Link>
      </div>
    </main>
  );
}
