from ex3.CardFactory import CardFactory
from ex3.GameStrategy import GameStrategy


class GameEngine:
    def __init__(self) -> None:
        self.configured = False
        self.turns_simulated = 0
        self.total_damage = 0
        self.cards_created = 0

    def configure_engine(
        self, factory: CardFactory, strategy: GameStrategy
        ) -> None:
        self.configured = True
        self.factory = factory
        self.strategy = strategy
        self.hand = [
            card for card_list in factory.create_themed_deck(3).values()
            for card in card_list
        ]
        self.battlefield = list()
        self.cards_created += 3

    def simulate_turn(self) -> dict:
        if self.configured is False:
            return dict()
        turn_result = self.strategy.execute_turn(self.hand, self.battlefield)
        self.turns_simulated += 1
        self.total_damage += turn_result["damage_dealt"]
        return turn_result

    def get_engine_status(self) -> dict:
        if self.configured is False:
            return dict()
        engine_status = {
            "turns_simulated": self.turns_simulated,
            "strategy": self.strategy.get_strategy_name(),
            "total_damage": self.total_damage,
            "cards_created": self.cards_created
        }
        return engine_status
