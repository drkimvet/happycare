# Happy Care

House-call veterinary practice of Dr. Yujin Kim, DVM, PhD. Dogs and cats in New York and New Jersey. Clients book and pay here for a house-call exam, a telemedicine consult, a USDA health certificate, or a quoted balance.

This is not an emergency hospital, not CE, and not a broker. Payments go to her Stripe account once `STRIPE_SECRET_KEY` is set.

```bash
npm install
npm test
npm run dev
```

## Live payments

Add these in [App Secrets](https://cursor.com/dashboard/apps/security/secrets):

- `STRIPE_SECRET_KEY` — Stripe secret key (starts with `sk_`)
- `STRIPE_WEBHOOK_SECRET` — webhook signing secret (starts with `whsec_`)

In Stripe, point the webhook at `/api/webhook` on the published app for `checkout.session.completed`. Turn on email receipts in Stripe so clients get a receipt.

Until those secrets are set, the site runs in sample mode and does not charge a card.

Listed prices live in `src/lib/catalog.ts`. USDA destination fees, dewormer, rabies titer, and timeline live in `src/lib/destinations.ts`. Certificates are issued in USDA VEHCS.
