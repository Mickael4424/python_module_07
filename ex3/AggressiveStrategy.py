from ex3.GameStrategy import GameStrategy
from typing import List, Dict, Any


class AggressiveStrategy(GameStrategy):
    def execute_turn(self, hand: list,
                     battlefield: List[Any]) -> Dict[str, Any]:
        cards_played = []
        damage = 0
        mana_used = 0
        for card in hand:
            if len(cards_played) >= 2:
                break
            cards_played.append(card.name)
            mana_used += card.cost
            if hasattr(card, "power"):
                damage += card.power
            elif hasattr(card, "value"):
                damage += card.value
            else:
                damage += 3
        return {
            "cards_played": cards_played,
            "mana_used": mana_used,
            "targets_attacked": ["Enemy Player"],
            "damage_dealt": damage
        }

    def get_strategy_name(self) -> str:
        return "AggressiveStrategy"

    def prioritize_targets(self, available_targets: List[Any]) -> List[Any]:
        return available_targets
