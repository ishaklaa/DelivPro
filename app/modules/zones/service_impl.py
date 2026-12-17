from sqlalchemy.exc import IntegrityError

from app.modules.zones.service import ZoneService
from app.modules.zones.repository import ZoneRepository
from app.modules.zones.models import Zone
from app.modules.zones.schemas import ZoneCreate, ZoneUpdate
from app.modules.zones.mapper import zone_to_response
from app.modules.zones.exceptions import (
    ZoneNotFoundException,
    ZoneCodePostalAlreadyExistsException
)
from app.core.exceptions import BusinessRuleException
from app.core.pagination import create_paginated_response


class ZoneServiceImpl(ZoneService):

    def __init__(self, repository: ZoneRepository):
        self.repository = repository

    def create_zone(self, data: ZoneCreate):
        existing_zone = self.repository.get_by_code_postal(
            data.code_postal
        )

        if existing_zone:
            raise ZoneCodePostalAlreadyExistsException()

        zone = Zone(**data.model_dump())

        try:
            self.repository.create(zone)
            self.repository.db.commit()
            self.repository.db.refresh(zone)

            return zone_to_response(zone)

        except IntegrityError:
            self.repository.db.rollback()
            raise ZoneCodePostalAlreadyExistsException()

        except Exception:
            self.repository.db.rollback()
            raise

    def get_zone(self, zone_id: int):
        zone = self.repository.get_by_id(zone_id)

        if not zone:
            raise ZoneNotFoundException()

        return zone_to_response(zone)

    def get_zones(
        self,
        page: int = 1,
        size: int = 10,
        sort: str = "id",
        q: str | None = None
    ):
        skip = (page - 1) * size

        zones = self.repository.get_all(
            skip=skip,
            limit=size,
            sort=sort,
            q=q
        )

        total = self.repository.count(q=q)

        items = [
            zone_to_response(zone)
            for zone in zones
        ]

        return create_paginated_response(
            items=items,
            total=total,
            page=page,
            size=size
        )

    def update_zone(self, zone_id: int, data: ZoneUpdate):
        zone = self.repository.get_by_id(zone_id)

        if not zone:
            raise ZoneNotFoundException()

        update_data = data.model_dump(exclude_unset=True)

        if not update_data:
            raise BusinessRuleException(
                "Aucune donnée à modifier"
            )

        if "nom" in update_data and update_data["nom"] is None:
            raise BusinessRuleException("Le nom ne peut pas être vide")

        if "code_postal" in update_data:
            code_postal = update_data["code_postal"]

            if code_postal is None:
                raise BusinessRuleException(
                    "Le code postal ne peut pas être vide"
                )

            existing_zone = self.repository.get_by_code_postal(
                code_postal
            )

            if existing_zone and existing_zone.id != zone_id:
                raise ZoneCodePostalAlreadyExistsException()

        for field, value in update_data.items():
            setattr(zone, field, value)

        try:
            self.repository.update(zone)
            self.repository.db.commit()
            self.repository.db.refresh(zone)

            return zone_to_response(zone)

        except IntegrityError:
            self.repository.db.rollback()
            raise ZoneCodePostalAlreadyExistsException()

        except Exception:
            self.repository.db.rollback()
            raise

    def delete_zone(self, zone_id: int):
        zone = self.repository.get_by_id(zone_id)

        if not zone:
            raise ZoneNotFoundException()

        try:
            self.repository.delete(zone)
            self.repository.db.commit()

        except IntegrityError:
            self.repository.db.rollback()
            raise BusinessRuleException(
                "Impossible de supprimer cette zone : elle est utilisée."
            )

        except Exception:
            self.repository.db.rollback()
            raise