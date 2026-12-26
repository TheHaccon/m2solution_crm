"""company settings and invoice issuer block

Revision ID: 002_company
Revises: 001_initial
Create Date: 2026-12-27
"""

from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

revision: str = "002_company"
down_revision: Union[str, Sequence[str], None] = "001_initial"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "company_settings",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("name", sa.String(255), nullable=False),
        sa.Column("address", sa.Text(), nullable=False, server_default=""),
        sa.Column("phone", sa.String(64), nullable=False, server_default=""),
        sa.Column("email", sa.String(255), nullable=False, server_default=""),
        sa.Column("website", sa.String(255), nullable=False, server_default=""),
    )

    op.add_column("invoices", sa.Column("show_company_on_invoice", sa.Boolean(), nullable=False, server_default=sa.true()))
    op.add_column("invoices", sa.Column("company_name", sa.String(255), nullable=True))
    op.add_column("invoices", sa.Column("company_address", sa.Text(), nullable=True))
    op.add_column("invoices", sa.Column("company_phone", sa.String(64), nullable=True))
    op.add_column("invoices", sa.Column("company_email", sa.String(255), nullable=True))
    op.add_column("invoices", sa.Column("company_website", sa.String(255), nullable=True))


def downgrade() -> None:
    op.drop_column("invoices", "company_website")
    op.drop_column("invoices", "company_email")
    op.drop_column("invoices", "company_phone")
    op.drop_column("invoices", "company_address")
    op.drop_column("invoices", "company_name")
    op.drop_column("invoices", "show_company_on_invoice")
    op.drop_table("company_settings")