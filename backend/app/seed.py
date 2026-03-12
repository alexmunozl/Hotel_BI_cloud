from sqlalchemy.orm import Session

from app.config import settings
from app.models import Role, User
from app.security import hash_password
from app.rbac import ROLE_ADMIN, ROLE_ANALYST, ROLE_VIEW


def ensure_seed_data(db: Session) -> None:
    roles = {r.name: r for r in db.query(Role).all()}
    for name in [ROLE_ADMIN, ROLE_ANALYST, ROLE_VIEW]:
        if name not in roles:
            role = Role(name=name)
            db.add(role)
            db.flush()
            roles[name] = role

    admin = db.query(User).filter(User.email == settings.first_admin_email).first()
    if not admin:
        admin = User(
            email=settings.first_admin_email,
            full_name="System Admin",
            password_hash=hash_password(settings.first_admin_password),
            role_id=roles[ROLE_ADMIN].id,
            is_active=True,
        )
        db.add(admin)

    db.commit()
