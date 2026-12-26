# Delivery: invoice-company-info

Status: pr_open

## Summary

Global company settings in the CRM, per-draft invoice issuer overrides, snapshot on send, and document layout matching the user mockup (name, address, phone, email, website).

## Issues

- Closes #28
- Closes #29
- Closes #30

## UI

- Nav **Company** → `/settings/company`
- Invoice form issuer section with show/hide checkbox
- `InvoiceDocument` issuer block order and website field

## API

- `GET` / `PATCH` `/api/company-settings`
- Invoice schemas extended; public invoice includes `show_company_on_invoice` and `company_website`

## Ops

- Migration `002_company` for existing DBs
- `COMPANY_WEBSITE` in `.env` / Compose