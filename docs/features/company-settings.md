# Feature: Company settings on invoices

Date: 2026-12-27

## What it does

Staff configure **default company contact info** (name, address, phone, email, website) used on invoices. On each **draft** invoice they can toggle whether the issuer block appears and override those fields. Values are **snapshotted when the invoice is sent** so public links stay stable.

## Behavior

- Singleton row in `company_settings` (id `1`). First `GET` seeds from `COMPANY_*` env vars if the row is missing.
- New drafts default to **show company** with fields merged from global settings unless overridden on create/PATCH.
- **Send** copies the effective issuer block onto the invoice row (or clears company columns when hidden).
- Staff preview and public document use the same merged view (draft) or snapshot (sent/paid). Legacy sent invoices without a snapshot still fall back to global settings on read.
- Issuer block order on the document: name (bold), address, phone, email, website. Empty lines are omitted.

## API

| Method | Path | Auth | Notes |
| ------ | ---- | ---- | ----- |
| GET | `/api/company-settings` | staff | Returns defaults |
| PATCH | `/api/company-settings` | staff | Partial update |

Invoice create/PATCH accept `show_company_on_invoice` and optional `company_*` overrides (draft only). `GET /api/invoices/{id}` includes resolved `company_*` fields.

## UI

- `/settings/company` — edit global defaults (nav: **Company**).
- Invoice new/edit — checkbox **Show company on this invoice** and issuer fields; link to global settings.

## Files

- `backend/app/models/company_settings.py`
- `backend/app/services/company_settings.py`
- `backend/app/api/company_settings.py`
- `backend/alembic/versions/007_company_settings.py`
- `frontend/src/pages/CompanySettingsPage.tsx`
- `frontend/src/pages/InvoiceFormPage.tsx`
- `frontend/src/components/InvoiceDocument.tsx`

## Follow-ups / out of scope

Logo on invoices, NEQ/tax IDs, per-user company profiles.