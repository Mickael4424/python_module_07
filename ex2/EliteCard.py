from ex2.Combatable import Combatable
from ex2.Magical import Magical
from ex0.Card import Card, Rarity
from typing import Any, Dict, List


class EliteCard(Card, Combatable, Magical):
    def __init__(self, name: str, cost: int, rarity: Rarity,
                 attack: int, health: int, mana: int) -> None:
        super().__init__(name, cost, rarity)
        if not isinstance(attack, int) or attack <= 0:
            raise ValueError("Attack must be a positive integer")
        if not isinstance(health, int) or health <= 0:
            raise ValueError("Health must be a positive integer")
        if not isinstance(mana, int) or mana < 0:
            raise ValueError("Mana must be non-negative")

        self.attack_power = attack
        self.health = health
        self.mana = mana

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
                'effect': "Elite card deployed with combat and magic abilities"
            }

    # Combatable
    def attack(self, target: any) -> Dict[str, Any]:
        return {
            'attacker': self.name,
            'target': target,
            'damage': self.attack_power,
            'combat_type': 'melee'
        }

    def defend(self, incoming_damage: int) -> Dict[str, Any]:
        damage_blocked = min(2, incoming_damage)
        damage_taken = incoming_damage - damage_blocked
        self.health -= damage_taken
        return {
            'defender': self.name,
            'damage_taken': damage_taken,
            'damage_blocked': damage_blocked,
            'remaining_health': self.health,
            'still_alive': self.health > 0
        }

    def get_combat_stats(self) -> Dict[str, Any]:
        return {
            'attack': self.attack_power,
            'health': self.health
        }

    # Magical.py
    def cast_spell(self, spell_name: str,
                   targets: List[Any]) -> Dict[str, Any]:
        mana_cost = 2
        if self.mana < mana_cost:
            return {
                'spell': None,
                'error': 'Not enough mana'
            }
        self.mana -= mana_cost
        return {
            'caster': self.name,
            'spell': spell_name,
            'targets': targets,
            'mana_used': mana_cost
        }

    def channel_mana(self, amount: int) -> Dict[str, Any]:
        self.mana += amount
        return {
            'channeled': amount,
            'total_mana': self.mana
        }

    def get_magic_stats(self) -> Dict[str, Any]:
        return {
            'mana': self.mana
        }
