from typing import Dict, Any, Union
from ex0.Card import Card, Rarity
from ex2.Combatable import Combatable
from ex4.Rankable import Rankable


class TournamentCard(Card, Combatable, Rankable):
    def __init__(self, name: str, cost: int, rarity: Rarity,
                 attack: int, health: int) -> None:
        super().__init__(name, cost, rarity)
        self.attack_power: int = attack
        self.health: int = health

        self.wins: int = 0
        self.losses: int = 0
        self.rating: int = 1200

    def play(self, game_state: Dict[str, Any]) -> Dict[str, str]:
        return {
            'card_played': self.name,
            'effect': 'Tournament card played'
        }

    def attack(self, target: str) -> Dict[str, Any]:
        return {
            'attacker': self.name,
            'target': target,
            'damage': self.attack_power,
        }

    def defend(self, incoming_damage: int) -> Dict[str, Union[int, str]]:
        self.health -= incoming_damage
        return {
            "damage_taken": incoming_damage,
            "remaining_health": self.health
        }

    def get_combat_stats(self) -> Dict[str, int]:
        return {
            "attack": self.attack_power,
            "health": self.health
        }

    def calculate_rating(self) -> int:
        self.rating = 1200 + (self.wins * 10) - (self.losses * 5)
        return self.rating

    def update_wins(self, wins: int) -> None:
        self.wins += wins
        self.rating = self.calculate_rating()

    def update_losses(self, losses: int) -> None:
        self.losses += losses
        self.rating = self.calculate_rating()

    def get_rank_info(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "wins": self.wins,
            "losses": self.losses,
            "rating": self.rating,
            "record": f"{self.wins}-{self.losses}"
        }

    def get_tournament_stats(self) -> Dict[str, Union[str, int]]:
        return {
            "name": self.name,
            "wins": self.wins,
            "losses": self.losses,
            "rating": self.rating
        }
