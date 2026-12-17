class SDMSException(Exception):
    def __init__(self, message: str, status_code: int = 400):
        self.message = message
        self.status_code = status_code
        super().__init__(message)


class ResourceNotFoundException(SDMSException):
    def __init__(self, message="Ressource introuvable"):
        super().__init__(message, 404)


class ConflictException(SDMSException):
    def __init__(self, message="Conflit de données"):
        super().__init__(message, 409)


class AccessDeniedException(SDMSException):
    def __init__(self, message="Accès refusé"):
        super().__init__(message, 403)


class BusinessRuleException(SDMSException):
    def __init__(self, message="Règle métier non respectée"):
        super().__init__(message, 409)