
from sqlalchemy.orm import Session

from app.modules.zones.models import Zone


class ZoneRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_all(
        self,
        skip: int = 0,
        limit: int = 10,
        sort: str = "id",
        q: str | None = None
    ):
        allowed_sort_fields = {
            "id": Zone.id,
            "nom": Zone.nom,
            "code_postal": Zone.code_postal
        }

        sort_column = allowed_sort_fields.get(sort, Zone.id)

        query = self.db.query(Zone)

        # Recherche par nom ou code postal
        if q:
            search = f"%{q}%"
            query = query.filter(
                (Zone.nom.ilike(search)) |
                (Zone.code_postal.ilike(search))
            )

        # Tri, pagination et récupération
        return (
            query
            .order_by(sort_column)
            .offset(skip)
            .limit(limit)
            .all()
        )

    def count(self, q: str | None = None) -> int:
        query = self.db.query(Zone)

        # Appliquer le même filtre que get_all()
        if q:
            search = f"%{q}%"
            query = query.filter(
                (Zone.nom.ilike(search)) |
                (Zone.code_postal.ilike(search))
            )

        return query.count()

    def get_by_id(self, zone_id: int) -> Zone | None:
        return (
            self.db.query(Zone)
            .filter(Zone.id == zone_id)
            .first()
        )

    def get_by_code_postal(
        self,
        code_postal: str
    ) -> Zone | None:
        return (
            self.db.query(Zone)
            .filter(Zone.code_postal == code_postal)
            .first()
        )

    def create(self, zone: Zone) -> Zone:
        self.db.add(zone)
        self.db.flush()
        self.db.refresh(zone)
        return zone

    def update(self, zone: Zone) -> Zone:
        self.db.flush()
        self.db.refresh(zone)
        return zone

    def delete(self, zone: Zone) -> None:
        self.db.delete(zone)
        self.db.flush()
