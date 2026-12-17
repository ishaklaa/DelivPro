from abc import ABC, abstractmethod

from app.modules.zones.schemas import ZoneCreate, ZoneUpdate


class ZoneService(ABC):

    @abstractmethod
    def create_zone(self, data: ZoneCreate):
        pass

    @abstractmethod
    def get_zone(self, zone_id: int):
        pass

    @abstractmethod
    def get_zones(
        self,
        page: int = 1,
        size: int = 10,
        sort: str = "id",
        q: str | None = None
    ):
        pass

    @abstractmethod
    def update_zone(self, zone_id: int, data: ZoneUpdate):
        pass

    @abstractmethod
    def delete_zone(self, zone_id: int):
        pass