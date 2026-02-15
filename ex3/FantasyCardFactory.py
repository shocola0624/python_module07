from ex0.Card import Card
from ex0.CreatureCard import CreatureCard
from ex1.SpellCard import SpellCard
from ex1.ArtifactCard import ArtifactCard
from ex3.CardFactory import CardFactory
import random
from tools.card_generator import CardGenerator


class FantasyCardFactory(CardFactory):
    def __init__(self) -> None:
        self.generator = CardGenerator()
        T = CardFactory.Type
        self.available_types = {
            "creatures": {
                T.DRAGON.value: "Fire Dragon",
                T.GOBLIN.value: "Goblin Warrior"
            },
            "spells": {
                T.FIREBALL.value: "Fireball"
            },
            "artifacts": {
                T.MANA_RING.value: "Ring of Wisdom"
            }
        }

    def create_creature(self, name_or_power: str | int | None = None) -> Card:
        if name_or_power is None:
            creature = self.generator.get_random_creature()

        elif isinstance(name_or_power, str):
            try:
                creature_types = self.available_types["creatures"]
                name_or_power = creature_types[name_or_power]
            except KeyError:
                pass
            creature = self.generator.get_creature(name_or_power)

        elif isinstance(name_or_power, int):
            creature = self.generator.get_random_creature()
            creature["attack"] = name_or_power

        creature_args = ("name", "cost", "rarity", "attack", "health")
        return CreatureCard(*(creature.get(arg) for arg in creature_args))

    def create_spell(self, name_or_power: str | int | None = None) -> Card:
        if name_or_power is None:
            spell = self.generator.get_random_spell()

        elif isinstance(name_or_power, str):
            try:
                spell_types = self.available_types["spells"]
                name_or_power = spell_types[name_or_power]
            except KeyError:
                pass
            spell = self.generator.get_spell(name_or_power)

        elif isinstance(name_or_power, int):
            spell = self.generator.get_random_spell()
            spell["cost"] = name_or_power

        spell_args = ("name", "cost", "rarity", "effect_type")
        return SpellCard(*(spell.get(arg) for arg in spell_args))

    def create_artifact(self, name_or_power: str | int | None = None) -> Card:
        if name_or_power is None:
            artifact = self.generator.get_random_artifact()

        elif isinstance(name_or_power, str):
            try:
                artifact_types = self.available_types["artifacts"]
                name_or_power = artifact_types[name_or_power]
            except KeyError:
                pass
            artifact = self.generator.get_artifact(name_or_power)

        elif isinstance(name_or_power, int):
            artifact = self.generator.get_random_artifact()
            artifact["cost"] = name_or_power

        artifact_args = ("name", "cost", "rarity", "durability", "effect")
        return ArtifactCard(*(artifact.get(arg) for arg in artifact_args))

    def create_themed_deck(self, size: int) -> dict:
        creatures = list()
        spells = list()
        artifacts = list()
        # types = [(create function, card list), ...]
        types = (
            (self.create_creature, creatures),
            (self.create_spell, spells),
            (self.create_artifact, artifacts)
        )

        for _ in range(size):
            create_card, card_list = random.choice(types)
            card_list.append(create_card())

        deck = {
            "creatures": creatures,
            "spells": spells,
            "artifacts": artifacts
        }
        return deck

    def get_supported_types(self) -> dict:
        supported_types = {
            k: [aval_type for aval_type in v.keys()]
            for k, v in self.available_types.items()
        }
        return supported_types
