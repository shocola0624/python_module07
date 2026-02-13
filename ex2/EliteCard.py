from typing import Any, Dict, List
from ex0.Card import Card
from ex2.Combatable import Combatable
from ex2.Magical import Magical


class EliteCard(Card, Combatable, Magical):
    def __init__(
            self,           name: str,          cost: int,      rarity: str,
            attack: int,    combat_type: str,   defence: int,   mana: int,
            health: int
            ) -> None:
        super().__init__(name, cost, rarity)
        card_data = {
            "type": Card.CardType.ELITE.value,
            "attack": attack,
            "combat_type": combat_type,
            "defence": defence,
            "mana": mana,
            "health": health
        }
        self.card_data.update(card_data)

    def play(self, game_state: Dict) -> Dict[str, Any]:
        play_result = super().play(game_state)

        available_mana = game_state.get("available_mana")
        if self.is_playable(available_mana):
            effect = "Elite summoned to battlefield"
        else:
            effect = "Failed to summon the card"

        play_result.update({"effect": effect})
        return play_result

    def get_card_info(self) -> Dict[str, Any]:
        return super().get_card_info()

    def is_playable(self, available_mana: int) -> bool:
        return super().is_playable(self, available_mana)

    def attack(self, target) -> Dict[str, Any]:
        card_data = self.card_data

        # target has no type hints
        # Both str and Card can be processed
        try:
            target_data = target.get_card_info()
            target_name = target_data.get("name")
        except AttributeError:
            target_name = target

        attack_result = {
            "attacker": card_data.get("name"),
            "target": target_name,
            "damage": card_data.get("attack"),
            "combat_type": card_data.get("combat_type")
        }
        return attack_result

    def defend(self, incoming_damage: int) -> Dict[str, Any]:
        card_data = self.card_data
        defence = card_data.get("defence")

        net_taken_damage = incoming_damage - defence
        if net_taken_damage > 0:
            card_data["health"] -= net_taken_damage
        still_alive = card_data.get("health") > 0

        defence_result = {
            "defender": card_data.get("name"),
            "damage_taken": incoming_damage,
            "damage_blocked": defence,
            "still_alive": still_alive
        }
        return defence_result

    def get_combat_stats(self) -> Dict[str, Any]:
        card_data = self.card_data
        combat_stats_key = ("attack", "combat_type")
        combat_stats = {
            key: card_data.get(key) for key in combat_stats_key
        }
        return combat_stats

    def cast_spell(self, spell_name: str, targets: List) -> Dict[str, Any]:
        card_data = self.card_data
        spell_result = {
            "caster": card_data.get("name"),
            "spell": spell_name,
            "targets": targets
        }

        try:
            from tools.card_generator import CardGenerator
            generator = CardGenerator()
            spell = generator.get_spell(spell_name)
            spell_result.update({"mana_used": spell.get("cost")})

        except ModuleNotFoundError as e:
            print(e)
        except TypeError:
            print(f"[ERROR] Spell name '{spell_name}' was not found")
        return spell_result

    def channel_mana(self, amount: int) -> Dict[str, int]:
        card_data = self.card_data
        card_data["mana"] += amount
        channel_result = {
            "channeld": amount,
            "total_mana": card_data.get("mana")
        }
        return channel_result

    def get_magic_stats(self) -> Dict[str, Any]:
        card_data = self.card_data
        magic_stats_key = ["mana"]
        magic_stats = {
            key: card_data.get(key) for key in magic_stats_key
        }
        return magic_stats
