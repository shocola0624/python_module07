from typing import Dict


class Combatable():
    def attack(self, target) -> Dict:
        pass

    def defend(self, incoming_damage: int) -> Dict:
        pass

    def get_combat_stats(self) -> Dict:
        pass
