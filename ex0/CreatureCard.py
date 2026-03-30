from ex0.Card import Card, Rarity
from typing import Dict, Any, Union


class CreatureCard(Card):
    def __init__(self, name: str, cost: int,
                 rarity: Rarity, attack: int, health: int) -> None:
        super().__init__(name, cost, rarity)

        if not isinstance(attack, int) or attack <= 0:
            raise ValueError("Attack must be a positive integer")

        if not isinstance(health, int) or health <= 0:
            raise ValueError("Health must be a positive integer")

        self.attack = attack
        self.health = health

    def play(self, game_state: Dict[str, Any]) -> Dict[str, Any]:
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
            'effect': 'Creature summoned to battlefield'
        }

    def attack_target(self, target: Any) -> Dict[str, Any]:
        target_name = target.get('name')\
         if isinstance(target, dict) else str(target)
        return {
            'attacker': self.name,
            'target': target_name,
            'damage_dealt': self.attack,
            'combat_resolved': True
        }

    def get_card_info(self) -> Dict[str, Union[str, int]]:
        info = super().get_card_info()
        info.update({
            'type': 'Creature',
            'attack': self.attack,
            'health': self.health
        })
        return info
