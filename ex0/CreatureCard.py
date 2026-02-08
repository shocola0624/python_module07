from typing import Any, Dict
from ex0.Card import Card


class CreatureCard(Card):

    def __init__(
            self, name: str, cost: int, rarity: str, attack: int, health: int
            ) -> None:
        super().__init__(name, cost, rarity)
        card_data = {
            "type": Card.CardType.CREATURE.value,
            "attack": attack,
            "health": health
        }
        self.card_data.update(card_data)

    def play(self, game_state: Dict) -> Dict[str, Any]:
        play_result = super().play(game_state)

        available_mana = game_state.get("available_mana")
        if self.is_playable(available_mana):
            effect = "Creature summoned to battlefield"
        else:
            effect = "Failed to summon the creature"

        play_result.update({"effect": effect})
        return play_result

    def attack_target(self, target: 'CreatureCard') -> Dict[str, Any]:
        attacker_name = self.card_data.get("name")
        damage_dealt = self.card_data.get("attack")
        target_name = target.get_card_info().get("name")
        attack_result = {
            "attacker": attacker_name,
            "target": target_name,
            "damage_dealt": damage_dealt,
            "combat_resolved": True
        }
        return attack_result
