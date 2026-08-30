from typing import Generic, TypeVar, Optional, Any
from pydantic import BaseModel

T = TypeVar("T")

class ApiResponse(BaseModel, Generic[T]):
    status: str
    message: str
    data: Optional[T] = None
    error: Optional[Any] = None

    @classmethod
    def success(cls, data: T = None, message: str = "Operación exitosa"):
        return cls(
            status="success",
            message=message,
            data=data,
            error=None
        )

    @classmethod
    def fail(cls, error: Any = None, message: str = "Ocurrió un error"):
        return cls(
            status="error",
            message=message,
            data=None,
            error=error
        )