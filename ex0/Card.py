from abc import ABC, abstractmethod
from typing import Any, Dict
from enum import Enum


class Card(ABC):

    class CardType(Enum):
        CREATURE = "Creature"
        SPELL = "Spell"
        ARTIFACT = "Artifact"
        ELITE = "Elite"
        TOURNAMENT = "Tournament"

    class Rarity(Enum):
        COMMON = "Common"
        UNCOMMON = "Uncommon"
        RARE = "Rare"
        LEGENDARY = "Legendary"

    def __init__(self, name: str, cost: int, rarity: str) -> None:
        self.card_data = {
            "name": name,
            "cost": cost,
            "rarity": rarity
        }

    @abstractmethod
    def play(self, game_state: Dict) -> Dict[str, Any]:
        name = self.card_data.get("name")

        available_mana = game_state.get("available_mana")
        if self.is_playable(available_mana):
            mana_used = self.card_data.get("cost")
            game_state["available_mana"] -= mana_used
        else:
            mana_used = 0

        play_result = {
            "card_played": name,
            "mana_used": mana_used,
            "effect": f"Played {name}"
        }
        return play_result

    def get_card_info(self) -> Dict[str, Any]:
        return self.card_data

    def is_playable(self, available_mana: int) -> bool:
        cost = self.card_data.get("cost")
        try:
            if available_mana >= cost:
                return True
        except TypeError:
            return False
        return False
