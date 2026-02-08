from typing import Optional
from ex0.CreatureCard import CreatureCard


def create_creature_card(creature_name: str) -> Optional[CreatureCard]:
    try:
        from tools.card_generator import CardGenerator

        generator = CardGenerator()
        creature = generator.get_creature(creature_name)
        name = creature.get("name")
        cost = creature.get("cost")
        rarity = creature.get("rarity")
        attack = creature.get("attack")
        health = creature.get("health")
        return CreatureCard(name, cost, rarity, attack, health)

    except ModuleNotFoundError as e:
        print(e)
        print("Follow Common Instruction IV.5 in subject.pdf")
        return None

    except AttributeError:
        print(f"Creature '{creature_name}' not found")
        return None


def main() -> None:
    fire_dragon = create_creature_card("Fire Dragon")
    goblin_warrior = create_creature_card("Goblin Warrior")
    if fire_dragon is None or goblin_warrior is None:
        return

    print("=== DataDeck Card Foundation ===\n")

    print("Testing Abstract Base Class Design:\n")
    available_mana = 6
    game_state = {"available_mana": available_mana}

    print("CreatureCard Info:")
    print(fire_dragon.get_card_info())
    print()

    print(f"Playing Fire Dragon with {available_mana} mana available:")
    print("Playable:", fire_dragon.is_playable(available_mana))
    print("Play result:", fire_dragon.play(game_state))
    print()

    print("Fire Dragon attacks Goblin Warrior:")
    print("Attack result:", fire_dragon.attack_target(goblin_warrior))
    print()

    available_mana = 3
    print(f"Testing insufficient mana ({available_mana} available):")
    print("Playable:", fire_dragon.is_playable(available_mana))
    print()

    print("Abstract pattern successfully demonstrated!")


if __name__ == "__main__":
    main()
