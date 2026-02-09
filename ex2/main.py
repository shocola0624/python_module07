from ex0.Card import Card
from ex2.EliteCard import EliteCard


def main() -> None:
    test_stats = {
        "name": "Arcane Warrior",       "cost": 42,
        "rarity": Card.Rarity.COMMON,   "attack": 5,
        "combat_type": "melee",         "defence": 3,
        "mana": 4,                      "health": 42
    }
    elitecard_args = (
        "name", "cost", "rarity", "attack", "combat_type",
        "defence", "mana", "health"
    )
    arcane_warrior = EliteCard(*(test_stats.get(i) for i in elitecard_args))
    targets = ["Enemy1", "Enemy2"]

    print("=== DataDeck Ability System ===\n")

    print("EliteCard capabilities:")
    print("- Card: ['play', 'get_card_info', 'is_playable']")
    print("- Combatable: ['attack', 'defend', 'get_combat_stats']")
    print("- Magical: ['cast_spell', 'channel_mana', 'get_magic_stats']")
    print()

    print("Playing Arcane Warrior (Elite Card):")
    print()

    print("Combat phase:")
    print("Attack result:", arcane_warrior.attack("Enemy"))
    print("Defense result:", arcane_warrior.defend(2))
    print()

    print("Magic phase:")
    print("Spell cast:", arcane_warrior.cast_spell("Fireball", targets))
    print("Mana channel:", arcane_warrior.channel_mana(3))
    print()

    print("Multiple interface implementation successful!")


if __name__ == "__main__":
    main()
