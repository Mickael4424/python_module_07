from abc import ABC, abstractmethod
from enum import Enum
from typing import Dict, Union


class Rarity(Enum):
    COMMON = 'Common'
    RARE = 'Rare'
    EPIC = 'Epic'
    LEGENDARY = 'Legendary'


class Card(ABC):
    def __init__(self, name: str, cost: int, rarity: Rarity) -> None:
        if not isinstance(name, str):
            raise ValueError("Name must be a string")
        self.name = name
        if not isinstance(cost, int) or cost <= 0:
            raise ValueError("Cost must be a positive integer")
        self.cost = cost
        if not isinstance(rarity, Rarity):
            raise ValueError("Rarity must be a enum value")
        self.rarity = rarity

    @abstractmethod
    def play(self, game_state: dict) -> dict:
        pass

    def get_card_info(self) -> Dict[str, Union[str, int]]:
        return {
            'name': self.name,
            'cost': self.cost,
            'rarity': self.rarity.value
        }

    def is_playable(self, available_mana: int) -> bool:
        return available_mana >= self.cost
