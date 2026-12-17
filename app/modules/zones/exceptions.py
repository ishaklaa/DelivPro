from app.core.exceptions import (
    ConflictException,
    ResourceNotFoundException
)


class ZoneNotFoundException(ResourceNotFoundException):
    def __init__(self):
        super().__init__("Zone introuvable")


class ZoneCodePostalAlreadyExistsException(ConflictException):
    def __init__(self):
        super().__init__("Ce code postal est déjà utilisé")