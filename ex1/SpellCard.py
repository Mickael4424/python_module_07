from ex0.Card import Card, Rarity
from typing import Dict, Any


class SpellCard(Card):
    def __init__(self, name: str, cost: int,
                 rarity: Rarity, effect: str) -> None:
        super().__init__(name, cost, rarity)
        if not isinstance(effect, str):
            raise ValueError("Effect_type must be a string")
        self.effect = effect

    def play(self, game_state: dict) -> Dict[str, Any]:
        if not isinstance(game_state, dict):
            raise ValueError("game_state must be a dictionary")
        player_mana = game_state.get('player_mana', 0)
        if not self.is_playable(player_mana):
            return {
                'card_played': None,
                'error': 'Not enough mana'
            }
        game_state['player_mana'] = player_mana - self.cost
        return {
                'card_played': self.name,
                'mana_used': self.cost,
                'effect': f'{self.effect}'
        }

    def resolve_effect(self, targets: list) -> Dict[str, Any]:
        return {
            "effect_type": self.effect,
            "targets_hit": len(targets)
        }
