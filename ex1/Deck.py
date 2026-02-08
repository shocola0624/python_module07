from typing import Any, Dict
from random import shuffle
from ex0.Card import Card


class Deck():
    def __init__(self) -> None:
        self.cards = []

    def add_card(self, card: Card) -> None:
        self.cards.append(card)

    def remove_card(self, card_name: str) -> bool:
        for card in self.cards:
            card_data = card.get_card_info()
            if card_name == card_data.get("name"):
                self.cards.remove(card)
                return True
        return False

    def shuffle(self) -> None:
        shuffle(self.cards)

    def draw_card(self) -> Card:
        return self.cards.pop()

    def get_deck_stats(self) -> Dict[str, Any]:
        total_cards = len(self.cards)
        total_costs = 0
        num_of_card_type = {
            Card.CardType.CREATURE.value: 0,
            Card.CardType.SPELL.value: 0,
            Card.CardType.ARTIFACT.value: 0
        }

        for card in self.cards:
            card_data = card.get_card_info()
            card_type = card_data.get("type")
            total_costs += card_data.get("cost")
            try:
                num_of_card_type[card_type] += 1
            except (KeyError, TypeError):
                pass
        try:
            avg_cost = total_costs / total_cards
        except ZeroDivisionError:
            avg_cost = 0

        deck_stats = {
            "total_cards": total_cards,
            "creatures": num_of_card_type[Card.CardType.CREATURE.value],
            "spells": num_of_card_type[Card.CardType.SPELL.value],
            "artifacts": num_of_card_type[Card.CardType.ARTIFACT.value],
            "avg_cost": avg_cost
        }
        return deck_stats
