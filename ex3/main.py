from ex3.AggressiveStrategy import AggressiveStrategy
from ex3.FantasyCardFactory import FantasyCardFactory
from ex3.GameEngine import GameEngine


def main() -> None:
    factory = FantasyCardFactory()
    game_state = {
        "available_mana": 42,
        "available_targets": [factory.create_creature("dragon")]
    }
    strategy = AggressiveStrategy(game_state)

    game_engine = GameEngine()
    game_engine.configure_engine(factory, strategy)

    hand = game_engine.hand

    print("=== DataDeck Game Engine ===\n")

    print("Configuring Fantasy Card Game...")
    print("Factory: FantasyCardFactory")
    print("Strategy:", strategy.get_strategy_name())
    print("Available types:", factory.get_supported_types())
    print()

    print("Simulating aggressive turn...")
    print("Hand:", [card.get_card_info().get("name") for card in hand])
    print()

    print("Turn execution:")
    turn_result = game_engine.simulate_turn()
    print("Strategy:", strategy.get_strategy_name())
    print(turn_result)
    print()

    print("Game Report:")
    print(game_engine.get_engine_status())
    print()

    print("Abstract Factory + Strategy Pattern: "
          "Maximum flexibility achieved!")


if __name__ == "__main__":
    main()
