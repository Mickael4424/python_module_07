from ex0.Card import Card, Rarity
from typing import Dict, Any


class ArtifactCard(Card):
    def __init__(self, name: str, cost: int,
                 rarity: Rarity, durability: int, effect: str) -> None:
        super().__init__(name, cost, rarity)
        if not isinstance(durability, int) or durability <= 0:
            raise ValueError("Durability must be a positive integer")
        if not isinstance(effect, str):
            raise ValueError("effect must be a string")

        self.durability = durability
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
                'effect': f'Permanent: {self.effect}'
        }

    def activate_ability(self) -> Dict[str, Any]:
        return {
            "ability": self.effect,
            "activated": True
        }
