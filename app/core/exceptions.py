class AppException(Exception):
    """Exception de base de l'application."""

    def __init__(
            self,
            message: str = "Une erreur est survenue",
            status_code: int = 400
    ):
        self.message = message
        self.status_code = status_code
        super().__init__(message)


class NotFoundException(AppException):

    def __init__(self, message: str = "Ressource introuvable"):
        super().__init__(message, 404)


class ConflictException(AppException):

    def __init__(self, message: str = "Cette ressource existe déjà"):
        super().__init__(message, 409)


class BadRequestException(AppException):

    def __init__(self, message: str = "Requête invalide"):
        super().__init__(message, 400)


class UnauthorizedException(AppException):

    def __init__(self, message: str = "Authentification requise"):
        super().__init__(message, 401)


class ForbiddenException(AppException):

    def __init__(self, message: str = "Accès interdit"):
        super().__init__(message, 403)
