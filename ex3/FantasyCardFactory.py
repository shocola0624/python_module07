
from ex0.CreatureCard import CreatureCard
from ex1.SpellCard import SpellCard
from ex1.ArtifactCard import ArtifactCard
from tools.card_generator import CardGenerator


class FantasyCardFactory:
    def __init__(self) -> None:
        self.generator = CardGenerator()

    def create_creature(self, name_or_power: str | int | None = None) -> Card:
        if name_or_power is None:
            creature = self.generator.get_random_creatures()
        elif isinstance(name_or_power, str):
            creature = self.generator.get_creature(name_or_power)
        elif isinstance(name_or_power, int):
            creature = self.generator.get_random_creatures()
            creature["attack"] = name_or_power
        creature_args = ("name", "cost", "rarity", "attack", "health")
        return CreatureCard(*(creature.get(arg) for arg in creature_args))

    def create_spell(self, name_or_power: str | int | None = None) -> Card:
        if name_or_power is None:
            spell = self.generator.get_random_spells()
        elif isinstance(name_or_power, str):
            spell = self.generator.get_spell(name_or_power)
        elif isinstance(name_or_power, int):
            spell = self.generator.get_random_spells()
            spell["attack"] = name_or_power
        spell_args = ("name", "cost", "rarity", "effect_type")
        return SpellCard(*(spell.get(arg) for arg in spell_args))

    def create_artifact(self, name_or_power: str | int | None = None) -> Card:
        if name_or_power is None:
            artifact = self.generator.get_random_artifacts()
        elif isinstance(name_or_power, str):
            artifact = self.generator.get_artifact(name_or_power)
        elif isinstance(name_or_power, int):
            artifact = self.generator.get_random_artifacts()
            artifact["attack"] = name_or_power
        artifact_args = ("name", "cost", "rarity", "durability", "effect")
        return ArtifactCard(*(artifact.get(arg) for arg in artifact_args))

    def create_themed_deck(self, size: int) -> dict:
        creatures = list()
        spells = list()
        artifacts = list()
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
        pass
