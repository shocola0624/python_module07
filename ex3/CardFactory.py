from abc import ABC, abstractmethod
from enum import Enum
from ex0.Card import Card


class CardFactory(ABC):
    class Type(Enum):
        DRAGON = "dragon"
        GOBLIN = "goblin"
        FIREBALL = "fireball"
        MANA_RING = "mana_ring"

    @abstractmethod
    def create_creature(self, name_or_power: str | int | None = None) -> Card:
        pass

    @abstractmethod
    def create_spell(self, name_or_power: str | int | None = None) -> Card:
        pass

    @abstractmethod
    def create_artifact(self, name_or_power: str | int | None = None) -> Card:
        pass

    @abstractmethod
    def create_themed_deck(self, size: int) -> dict:
        pass

    @abstractmethod
    def get_supported_types(self) -> dict:
        pass
