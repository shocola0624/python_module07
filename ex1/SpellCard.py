from typing import Any, Dict, List
from ex0.Card import Card


class SpellCard(Card):
    def __init__(
            self, name: str, cost: int, rarity: str, effect_type: str
            ) -> None:
        super().__init__(name, cost, rarity)
        card_data = {
            "type": Card.CardType.SPELL.value,
            "effect_type": effect_type
        }
        self.card_data.update(card_data)

    def play(self, game_state: Dict) -> Dict[str, Any]:
        play_result = super().play(game_state)

        available_mana = game_state.get("available_mana")
        effect_type = self.card_data.get("effect_type")
        cost = self.card_data.get("cost")
        effect_messages = {
            "damage": f"Deal {cost} damage to target",
            "heal": f"Heal +{cost}HP",
            "buff": "Apply a buff"
        }

        if self.is_playable(available_mana):
            try:
                effect = effect_messages[effect_type]
            except KeyError:
                effect = "[ERROR] Unknown effect type"
        else:
            effect = "Failed to cast a magic"

        play_result.update({"effect": effect})
        return play_result

    def resolve_effect(self, targets: List) -> Dict[str, Any]:
        cost = self.card_data.get("cost")
        result = {"targets": targets}

        effect_type = self.card_data.get("effect_type")
        if effect_type == "damage":
            result.update({"damage_dealt": cost, "combat_resolved": True})
        else:
            result.update({"combat_resolved": False})
        return result
