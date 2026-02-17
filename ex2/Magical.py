from abc import ABC, abstractmethod
from typing import Any, Dict


class Magical(ABC):
    @abstractmethod
    def cast_spell(self, spell_name: str, targets: list) -> Dict[str, Any]:
        pass

    @abstractmethod
    def channel_mana(self, amount: int) -> Dict[str, int]:
        pass

    @abstractmethod
    def get_magic_stats(self) -> Dict[str, Any]:
        pass
