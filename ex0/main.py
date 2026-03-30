from ex0.CreatureCard import CreatureCard
from ex0.Card import Rarity
from typing import Dict, Any


def main() -> None:

    print("\n=== DataDeck Card Foundation ===")

    print("\nTesting Abstract Base Class Design:")

    # === CreatureCard Info ===
    print("\nCreatureCard Info:")
    fire_dragon_1 = CreatureCard('Fire Dragon', 5, Rarity.LEGENDARY, 7, 5)
    print(fire_dragon_1.get_card_info())

    # === Playing Fire Dragon ===
    game_state: Dict[str, Any] = {
        'player_mana': 6,
    }
    print(f"\nPlaying Fire Dragon with {game_state['player_mana']} "
          f"mana available")
    print(f"Playable: {fire_dragon_1.is_playable(game_state['player_mana'])}")
    print(f"Play result: {fire_dragon_1.play(game_state)}")
    # print(f"available mana after playing: {game_state['player_mana']}")

    # === Fire Dragon attacks Goblin Warrior ===
    goblin: Dict[str, Any] = {
        'name': 'Goblin Warrior',
        'health': 3,
        'attack': 2
    }
    print("\nFire Dragon attacks Goblin Warrior:")
    result = fire_dragon_1.attack_target(goblin)
    print(f"Attack result: {result}")

    # === Testing insufficient mana ===
    print("\nTesting insufficient mana (3 available):")
    fire_dragon_1_mana = 3
    print(f"Playable: {fire_dragon_1.is_playable(fire_dragon_1_mana)}")

    # === Abstract pattern successfully ===
    print("\nAbstract pattern successfully demonstrated!")


if __name__ == "__main__":
    main()
