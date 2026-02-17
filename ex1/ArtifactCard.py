from typing import Any, Dict
from ex0.Card import Card


class ArtifactCard(Card):
    def __init__(
            self, name: str, cost: int, rarity: str,
            durability: int, effect: str
            ) -> None:
        super().__init__(name, cost, rarity)
        card_data = {
            "type": Card.CardType.ARTIFACT.value,
            "durability": durability,
            "effect": effect
        }
        self.card_data.update(card_data)

    def play(self, game_state: Dict) -> Dict[str, Any]:
        play_result = super().play(game_state)

        effect = self.card_data.get("effect")
        play_result.update({"effect": effect})
        return play_result

    def activate_ability(self) -> Dict[str, Any]:
        ability_result = {
            "durability": self.card_data.get("durability"),
            "effect": self.card_data.get("effect")
        }
        return ability_result
