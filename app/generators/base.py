from abc import ABC, abstractmethod
from pydantic import BaseModel


class BaseGenerator(ABC):

    @abstractmethod
    def generate(self, count: int, **kwargs) -> list[BaseModel]:
        pass
