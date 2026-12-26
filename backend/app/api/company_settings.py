from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.deps import get_current_user
from app.models.user import User
from app.schemas.company_settings import CompanySettingsOut, CompanySettingsUpdate
from app.services.company_settings import get_company_settings

router = APIRouter(prefix="/api/company-settings", tags=["company-settings"])


@router.get("", response_model=CompanySettingsOut)
def read_company_settings(
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
) -> CompanySettingsOut:
    return get_company_settings(db)


@router.patch("", response_model=CompanySettingsOut)
def update_company_settings(
    body: CompanySettingsUpdate,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
) -> CompanySettingsOut:
    row = get_company_settings(db)
    for key, value in body.model_dump(exclude_unset=True).items():
        setattr(row, key, value if value is not None else "")
    db.commit()
    db.refresh(row)
    return row