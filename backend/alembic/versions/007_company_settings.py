"""company settings and invoice issuer block

Revision ID: 007_company
Revises: 006_projects
Create Date: 2026-12-27
"""

from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

revision: str = "007_company"
down_revision: Union[str, Sequence[str], None] = "006_projects"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def _has_table(insp: sa.Inspector, name: str) -> bool:
    return name in insp.get_table_names()


def _has_column(insp: sa.Inspector, table: str, column: str) -> bool:
    return column in {c["name"] for c in insp.get_columns(table)}


def upgrade() -> None:
    bind = op.get_bind()
    insp = sa.inspect(bind)

    if not _has_table(insp, "company_settings"):
        op.create_table(
            "company_settings",
            sa.Column("id", sa.Integer(), primary_key=True),
            sa.Column("name", sa.String(255), nullable=False),
            sa.Column("address", sa.Text(), nullable=False, server_default=""),
            sa.Column("phone", sa.String(64), nullable=False, server_default=""),
            sa.Column("email", sa.String(255), nullable=False, server_default=""),
            sa.Column("website", sa.String(255), nullable=False, server_default=""),
        )

    if not _has_column(insp, "invoices", "show_company_on_invoice"):
        op.add_column(
            "invoices",
            sa.Column("show_company_on_invoice", sa.Boolean(), nullable=False, server_default=sa.true()),
        )
    if not _has_column(insp, "invoices", "company_name"):
        op.add_column("invoices", sa.Column("company_name", sa.String(255), nullable=True))
    if not _has_column(insp, "invoices", "company_address"):
        op.add_column("invoices", sa.Column("company_address", sa.Text(), nullable=True))
    if not _has_column(insp, "invoices", "company_phone"):
        op.add_column("invoices", sa.Column("company_phone", sa.String(64), nullable=True))
    if not _has_column(insp, "invoices", "company_email"):
        op.add_column("invoices", sa.Column("company_email", sa.String(255), nullable=True))
    if not _has_column(insp, "invoices", "company_website"):
        op.add_column("invoices", sa.Column("company_website", sa.String(255), nullable=True))


def downgrade() -> None:
    bind = op.get_bind()
    insp = sa.inspect(bind)
    if _has_column(insp, "invoices", "company_website"):
        op.drop_column("invoices", "company_website")
    if _has_column(insp, "invoices", "company_email"):
        op.drop_column("invoices", "company_email")
    if _has_column(insp, "invoices", "company_phone"):
        op.drop_column("invoices", "company_phone")
    if _has_column(insp, "invoices", "company_address"):
        op.drop_column("invoices", "company_address")
    if _has_column(insp, "invoices", "company_name"):
        op.drop_column("invoices", "company_name")
    if _has_column(insp, "invoices", "show_company_on_invoice"):
        op.drop_column("invoices", "show_company_on_invoice")
    if _has_table(insp, "company_settings"):
        op.drop_table("company_settings")