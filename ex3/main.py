from ex3.FantasyCardFactory import FantasyCardFactory
from ex3.AggressiveStrategy import AggressiveStrategy
from ex3.GameEngine import GameEngine
from typing import Dict, Any


def main() -> None:
    print("\n=== DataDeck Game Engine ===")

    engine = GameEngine()
    factory = FantasyCardFactory()
    strategy = AggressiveStrategy()

    print("\nConfiguring Fantasy Card Game...")
    engine.configure_engine(factory, strategy)
    print(f"Factory: {factory.__class__.__name__}")
    print(f"Strategy: {strategy.get_strategy_name()}")
    print(f"Available types: {factory.get_supported_types()}")

    print("\nSimulating aggressive turn...")
    result: Dict[str, Any] = engine.simulate_turn()

    print("\nTurn execution:")
    print(f"Strategy: {strategy.get_strategy_name()}")
    print("Actions:", result)

    print("\nGame Report:")
    status: Dict[str, Any] = engine.get_engine_status()
    print(status)

    print("\nAbstract Factory + Strategy Pattern: "
          "Maximum flexibility achieved!")


if __name__ == "__main__":
    main()
