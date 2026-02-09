from typing import Any, Dict


class Combatable():
    def attack(self, target) -> Dict[str, Any]:
        pass

    def defend(self, incoming_damage: int) -> Dict[str, Any]:
        pass

    def get_combat_stats(self) -> Dict[str, Any]:
        pass
