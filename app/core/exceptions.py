from fastapi import HTTPException, status


class AppBaseException(Exception):

    def __init__(self, message: str, status_code: int = status.HTTP_400_BAD_REQUEST):
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)


class InvalidCredentialsException(AppBaseException):
    def __init__(self):
        super().__init__(
            message="Invalid credentials",
            status_code=status.HTTP_401_UNAUTHORIZED,
        )


class AlreadyExistsException(AppBaseException):
    def __init__(self):
        super().__init__(
            message="UserModel already exists",
            status_code=status.HTTP_409_CONFLICT,
        )


class NotFoundException(AppBaseException):
    def __init__(self):
        super().__init__(
            message="UserModel not found",
            status_code=status.HTTP_404_NOT_FOUND,
        )


class UnauthorizedException(AppBaseException):
    def __init__(self):
        super().__init__(
            message="Unauthorized", status_code=status.HTTP_401_UNAUTHORIZED
        )


class AlreadyLockedException(AppBaseException):
    def __init__(self):
        super().__init__(
            message="UserModel already locked", status_code=status.HTTP_409_CONFLICT
        )


class NotLockedException(AppBaseException):
    def __init__(self):
        super().__init__(
            message="UserModel not locked", status_code=status.HTTP_409_CONFLICT
        )
