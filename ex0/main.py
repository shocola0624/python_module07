#!/usr/bin/env python3

def main() -> None:
    try:
        from ex0.CreatureCard import CreatureCard
        from tools.card_generator import CardGenerator
    except ModuleNotFoundError as e:
        print(e)
        return

    generator = CardGenerator()
    fire_dragon = generator.get_creature("Fire Dragon")
    name = fire_dragon.get("name")
    cost = fire_dragon.get("cost")
    rarity = fire_dragon.get("rarity")
    attack = fire_dragon.get("attack")
    health = fire_dragon.get("health")
    creature_card = CreatureCard(name, cost, rarity, attack, health)

    print("=== DataDeck Card Foundation ===\n")

    print("Testing Abstract Base Class Design:\n")

    print("CreatureCard Info:")
    creature_card.get_card_info()
    print()

    print("Playing Fire Dragon with 6 mana available:")
    print("Playable:", creature_card.is_playable())
    print("Play result:", creature_card.play())
