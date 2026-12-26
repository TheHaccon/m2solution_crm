from dataclasses import dataclass

from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.company_settings import CompanySettings
from app.models.invoice import Invoice


@dataclass
class CompanyBlock:
    show: bool
    name: str
    address: str
    phone: str
    email: str
    website: str


def _defaults_from_env() -> CompanySettings:
    return CompanySettings(
        id=1,
        name=settings.company_name,
        address=settings.company_address,
        phone=settings.company_phone,
        email=settings.company_email,
        website=settings.company_website,
    )


def get_company_settings(db: Session) -> CompanySettings:
    row = db.get(CompanySettings, 1)
    if row is None:
        row = _defaults_from_env()
        db.add(row)
        db.commit()
        db.refresh(row)
    return row


def merged_company_block(invoice: Invoice, db: Session) -> CompanyBlock:
    if not invoice.show_company_on_invoice:
        return CompanyBlock(show=False, name="", address="", phone="", email="", website="")

    global_settings = get_company_settings(db)
    name = invoice.company_name if invoice.company_name is not None else global_settings.name
    address = invoice.company_address if invoice.company_address is not None else global_settings.address
    phone = invoice.company_phone if invoice.company_phone is not None else global_settings.phone
    email = invoice.company_email if invoice.company_email is not None else global_settings.email
    website = invoice.company_website if invoice.company_website is not None else global_settings.website
    return CompanyBlock(show=True, name=name, address=address, phone=phone, email=email, website=website)


def snapshot_company_on_send(invoice: Invoice, db: Session) -> None:
    block = merged_company_block(invoice, db)
    if not block.show:
        invoice.company_name = None
        invoice.company_address = None
        invoice.company_phone = None
        invoice.company_email = None
        invoice.company_website = None
        return
    invoice.company_name = block.name
    invoice.company_address = block.address
    invoice.company_phone = block.phone
    invoice.company_email = block.email
    invoice.company_website = block.website


def company_block_for_sent_invoice(invoice: Invoice, db: Session) -> CompanyBlock:
    """Sent/paid invoices use stored columns; legacy rows without snapshot fall back to global settings."""
    if not invoice.show_company_on_invoice:
        return CompanyBlock(show=False, name="", address="", phone="", email="", website="")
    if invoice.company_name is not None:
        return CompanyBlock(
            show=True,
            name=invoice.company_name,
            address=invoice.company_address or "",
            phone=invoice.company_phone or "",
            email=invoice.company_email or "",
            website=invoice.company_website or "",
        )
    global_settings = get_company_settings(db)
    return CompanyBlock(
        show=True,
        name=global_settings.name,
        address=global_settings.address,
        phone=global_settings.phone,
        email=global_settings.email,
        website=global_settings.website,
    )