from ex3.GameStrategy import GameStrategy
from ex3.CardFactory import CardFactory
from typing import Dict, Any, Optional


class GameEngine:

    def __init__(self) -> None:
        self.factory: Optional[CardFactory] = None
        self.strategy: Optional[GameStrategy] = None
        self.turns: int = 0
        self.total_damage: int = 0

    def configure_engine(self, factory: CardFactory,
                         strategy: GameStrategy) -> None:
        self.factory = factory
        self.strategy = strategy
        self.hand = self.factory.create_themed_deck(10)

    def simulate_turn(self) -> Dict[str, Any]:
        if not self.factory or not self.strategy:
            raise Exception("Engine not configured")
        hand = [
            self.factory.create_creature(),
            self.factory.create_spell(),
            self.factory.create_artifact()
        ]
        print("Hand:", [f"{card.name} ({card.cost})" for card in hand])
        battlefield = []
        result = self.strategy.execute_turn(hand, battlefield)
        self.turns += 1
        self.total_damage += result.get("damage_dealt", 0)
        return result

    def get_engine_status(self) -> Dict[str, Any]:
        return {
            "turns_simulated": self.turns,
            "strategy_used": self.strategy.get_strategy_name(),
            "total_damage": self.total_damage,
            "cards_created": len(self.hand)
        }
