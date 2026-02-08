from typing import Any, Dict, List
from ex0.Card import Card
from ex2.Combatable import Combatable
from ex2.Magical import Magical


class EliteCard(Card, Combatable, Magical):
    def play(self, game_state: Dict) -> Dict[str, Any]:
        play_result = super(Card).play(game_state)

    def attack(self, target) -> Dict[str, Any]:
        pass

    def cast_spell(self, spell_name: str, targets: List) -> Dict:
        pass
