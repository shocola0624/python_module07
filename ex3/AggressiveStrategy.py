from typing import Any, Dict, List, Optional
from ex0.Card import Card
from ex3.GameStrategy import GameStrategy


class AggressiveStrategy(GameStrategy):
    def __init__(self, game_state: Optional[Dict[str, Any]]) -> None:
        self.game_state = game_state

    def execute_turn(self, hand: List[Card], battlefield: List[Card]) -> Dict:
        game_state = self.game_state
        if game_state is None:
            return dict()
        mana = game_state.get("available_mana")
        available_targets = game_state.get("available_targets")
        hand.sort(key=lambda d: d.get_card_info().get("cost"))
        cards_played = list()
        mana_used = 0
        damage_dealt = 0
        summonable_types = (
            Card.CardType.CREATURE.value,
            Card.CardType.ELITE.value
        )
        SPELL = Card.CardType.SPELL.value

        for c in hand:
            card_info = c.get_card_info()
            cost = card_info.get("cost")
            if mana < cost:
                break
            else:
                play = c.play(game_state)
                card_name = card_info.get("name")
                cards_played.append(card_name)
                hand.remove(c)
                card_type = card_info.get("type")
                mana_used += cost
                mana -= cost
                # summonable types: summon
                if card_type in summonable_types:
                    battlefield.append(c)
                # spell type:
                elif card_type == SPELL:
                    damage_dealt += cost
        game_state["available_mana"] = mana

        for c in battlefield:
            card_info = c.get_card_info()
            attack = card_info.get("attack")
            if attack:
                damage_dealt += attack

        prioritized_targets = self.prioritize_targets(available_targets)
        targets_attacked = [
            card.get_card_info().get("name") for card in prioritized_targets
        ]
        action_result = {
            "cards_played": cards_played,
            "mana_used": mana_used,
            "targets_attacked": targets_attacked,
            "damage_dealt": damage_dealt
        }
        return action_result

    def get_strategy_name(self) -> str:
        return "AggressiveStrategy"

    def prioritize_targets(self, available_targets: List[Card]) -> List[Card]:
        target_list = list()
        target_card_type = (
            Card.CardType.CREATURE.value,
            Card.CardType.ELITE.value
        )

        # Targets enemy creatures
        for target in available_targets:
            try:
                target_data = target.get_card_info()
                if target_data["type"] in target_card_type:
                    target_list.append(target)
            except (AttributeError, KeyError):
                pass

        # Arrange from lowest to highest health
        target_list.sort(key=lambda d: d.get_card_info().get("health"))
        return target_list
