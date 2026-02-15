from ex4.TournamentCard import TournamentCard
from ex4.TournamentPlatform import TournamentPlatform


def main() -> None:
    tournament_args = (
        "name",  "cost", "rarity", "attack", "combat_type", "defence",
        "mana", "health", "wins", "losses", "rating"
    )
    dragon_data = {
        "name": "Fire Dragon",  "cost": 5,              "rarity": "Legendary",
        "attack": 42,           "combat_type": "melee", "defence": 24,
        "mana": 5,              "health": 5,            "wins": 0,
        "losses": 0,            "rating": 1200
    }
    wizard_data = {
        "name": "Ice Wizard",   "cost": 5,              "rarity": "Legendary",
        "attack": 0,            "combat_type": "melee", "defence": 24,
        "mana": 42,             "health": 5,            "wins": 0,
        "losses": 0,            "rating": 1150
    }

    print("=== DataDeck Tournament Platform ===\n")

    print("Registering Tournament Cards...\n")
    dragon = TournamentCard(*(dragon_data[i] for i in tournament_args))
    wizard = TournamentCard(*(wizard_data[i] for i in tournament_args))
    cards = (dragon, wizard)

    platform = TournamentPlatform()
    for c in cards:
        name = c.get_card_info().get("name")
        card_id = platform.register_card(c)
        rating = c.get_card_info().get("rating")
        wins = c.get_card_info().get("wins")
        losses = c.get_card_info().get("losses")
        print(f"{name} (ID: {card_id}):")
        print("- Interfaces: [Card, Combatable, Rankable]")
        print(f"- Rating: {rating}")
        print(f"- Record: {wins}-{losses}")
        print()

    print("Creating tournament match...")
    match_result = platform.create_match(
        *(c.get_card_info().get("id") for c in cards)
    )
    print(f"Match result: {match_result}")
    print()

    print("Tournament Leaderboard:")
    leaderboard = platform.get_leaderboard()
    for i, result in enumerate(leaderboard):
        print(f"{i+1}. {result}")
    print()

    print("Platform Report:")
    print(platform.generate_tournament_report())
    print()

    print("=== Tournament Platform Successfully Deployed! ===")
    print("All abstract patterns working together harmoniously!")


if __name__ == "__main__":
    main()
