"""Reset a staff user's password.

Usage (from backend/):
  python scripts/reset_password.py admin@m2solution.com
"""

from __future__ import annotations

import getpass
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from sqlalchemy import select

from app.core.database import SessionLocal
from app.core.security import hash_password
from app.models.user import User


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python scripts/reset_password.py <email>")
        sys.exit(1)

    email = sys.argv[1].strip().lower()
    password = getpass.getpass("New password: ")
    confirm = getpass.getpass("Confirm password: ")
    if not password:
        print("Password cannot be empty.")
        sys.exit(1)
    if password != confirm:
        print("Passwords do not match.")
        sys.exit(1)

    db = SessionLocal()
    try:
        user = db.scalar(select(User).where(User.email == email))
        if user is None:
            print("No staff user with that email.")
            sys.exit(1)
        user.password_hash = hash_password(password)
        db.commit()
        print("Password updated. Sign in with the new password.")
    finally:
        db.close()


if __name__ == "__main__":
    main()
