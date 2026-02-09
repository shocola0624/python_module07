from typing import Optional
from ex0.CreatureCard import CreatureCard
from ex1.SpellCard import SpellCard
from ex1.ArtifactCard import ArtifactCard
from ex1.Deck import Deck


def create_creature_card(creature_name: str) -> Optional[CreatureCard]:
    try:
        from tools.card_generator import CardGenerator

        creature_args = ("name", "cost", "rarity", "attack", "health")
        generator = CardGenerator()
        creature = generator.get_creature(creature_name)
        return CreatureCard(*(creature.get(arg) for arg in creature_args))

    except ModuleNotFoundError as e:
        print(e)
        print("Follow Common Instruction IV.5 in subject.pdf")
        return None

    except AttributeError:
        print(f"Creature '{creature_name}' not found")
        return None


def create_spell_card(spell_name: str) -> Optional[SpellCard]:
    try:
        from tools.card_generator import CardGenerator

        spell_args = ("name", "cost", "rarity", "effect_type")
        generator = CardGenerator()
        spell = generator.get_spell(spell_name)
        return SpellCard(*(spell.get(arg) for arg in spell_args))

    except ModuleNotFoundError as e:
        print(e)
        print("Follow Common Instruction IV.5 in subject.pdf")
        return None

    except AttributeError:
        print(f"Spell '{spell_name}' not found")
        return None


def create_artifact_card(artifact_name: str) -> Optional[ArtifactCard]:
    try:
        from tools.card_generator import CardGenerator

        artifact_args = ("name", "cost", "rarity", "durability", "effect")
        generator = CardGenerator()
        artifact = generator.get_artifact(artifact_name)
        return ArtifactCard(*(artifact.get(arg) for arg in artifact_args))

    except ModuleNotFoundError as e:
        print(e)
        print("Follow Common Instruction IV.5 in subject.pdf")
        return None

    except AttributeError:
        print(f"Artifact '{artifact_name}' not found")
        return None


def main() -> None:
    deck = Deck()
    game_state = {"available_mana": 100}
    fire_dragon = create_creature_card("Fire Dragon")
    lightning_bolt = create_spell_card("Lightning Bolt")
    mana_crystal = create_artifact_card("Mana Crystal")
    cards = [fire_dragon, lightning_bolt, mana_crystal]
    for card in cards:
        if card is not None:
            deck.add_card(card)
    deck.shuffle()

    print("=== DataDeck Deck Builder ===\n")

    print("Building deck with different card types...")
    print("Deck stats:", deck.get_deck_stats())
    print()

    print("Drawing and playing cards:")
    print()

    for _ in range(3):
        card = deck.draw_card()
        card_data = card.get_card_info()
        card_name = card_data.get("name")
        card_type = card_data.get("type")
        print(f"Drew: {card_name} ({card_type})")
        print("Play result:", card.play(game_state))
        print()

    print("Polymorphism in action: Same interface, different card behaviors!")


if __name__ == "__main__":
    main()
