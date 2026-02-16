from typing import Any, Dict
from ex0.Card import Card
from ex2.Combatable import Combatable
from ex4.Rankable import Rankable


class TournamentCard (Card, Combatable, Rankable):
    def __init__(
        self,           name: str,          cost: int,          rarity: str,
        attack: int,    combat_type: str,   defence: int,       mana: int,
        health: int,    wins: int = 0,      losses: int = 0,
        rating: int = 1200
    ) -> None:
        super().__init__(name, cost, rarity)
        card_data = {
            "type": Card.CardType.TOURNAMENT.value,
            "attack": attack,
            "combat_type": combat_type,
            "defence": defence,
            "mana": mana,
            "health": health,
            "wins": wins,
            "losses": losses,
            "rating": rating
        }
        self.card_data.update(card_data)

    def play(self, game_state: Dict) -> Dict[str, Any]:
        play_result = super().play(game_state)
        return play_result

    def get_card_info(self) -> Dict[str, Any]:
        card_data = super().get_card_info()
        return card_data

    def is_playable(self, available_mana: int) -> bool:
        return super().is_playable(available_mana)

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

    def calculate_rating(self) -> int:
        rating = self.card_data["rating"]
        wins = self.card_data["wins"]
        losses = self.card_data["losses"]
        latest_rate = rating + (wins - losses) * 16
        return latest_rate

    def update_wins(self, wins: int) -> None:
        self.card_data["wins"] = wins

    def update_losses(self, losses: int) -> None:
        self.card_data["losses"] = losses

    def get_rank_info(self) -> dict:
        rank_info_keys = ("id", "wins", "losses", "rating")
        return {
            k: v for k, v in self.card_data.items() if k in rank_info_keys
        }
