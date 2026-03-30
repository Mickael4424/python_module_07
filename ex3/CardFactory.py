from abc import ABC, abstractmethod
from ex0.Card import Card
from typing import List, Dict, Union


class CardFactory(ABC):

    @abstractmethod
    def create_creature(self, name_or_power:
                        Union[str | int | None] = None) -> Card:
        pass

    @abstractmethod
    def create_spell(self, name_or_power:
                     Union[str | int | None] = None) -> Card:
        pass

    @abstractmethod
    def create_artifact(self, name_or_power:
                        Union[str | int | None] = None) -> Card:
        pass

    @abstractmethod
    def create_themed_deck(self, size: int) -> List[Card]:
        pass

    @abstractmethod
    def get_supported_types(self) -> Dict[str, List[str]]:
        pass
