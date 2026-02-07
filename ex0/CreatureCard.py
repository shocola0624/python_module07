from ex0.Card import Card


class CreatureCard(Card):
    def __init__(self, name: str, cost: int, rarity: str, attack: int, health: int) -> None:
        self.card_data = {
            "name": name,
            "cost": cost,
            "rarity": rarity,
            "type": "Creature",
            "attack": attack,
            "health": health
        }

    def play(self, game_state: dict) -> dict:
        name = self.card_data.get("name")

        available_mana = game_state.get("available_mana")
        if self.is_playable(available_mana):
            mana_used = self.card_data.get("cost")
            effect = "Creature summoned to battlefield"
        else:
            mana_used = 0
            effect = "Failed to summon the creature"

        play_result = {
            "card_played": name,
            "mana_used": mana_used,
            "effect": effect
        }
        return play_result

    def get_card_info(self) -> dict:
        return self.card_data

    def is_playable(self, available_mana: int) -> bool:
        cost = self.card_data.get("cost")
        try:
            if available_mana >= cost:
                return True
        except TypeError:
            return False
        return False

    def attack_target(self, target: 'CreatureCard') -> dict:
        attacker_name = self.card_data.get("name")
        damage_dealt = self.card_data.get("attack")
        target_name = target.get("name")
        result = {
            "attacker": attacker_name,
            "target": target_name,
            "damage_dealt": damage_dealt,
            "combat_resolved": True
        }
