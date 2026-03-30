from ex0.CreatureCard import CreatureCard
from ex0.Card import Rarity
from ex1.Deck import Deck
from ex1.ArtifactCard import ArtifactCard
from ex1.SpellCard import SpellCard
from typing import Dict, Any


def main() -> None:

    print("\n=== DataDeck Deck Builder ===")

    # Building deck with different card types...
    print("\nBuilding deck with different card types")

    deck1 = Deck()
    deck1.add_card(CreatureCard('Fire Dragon',
                                5, Rarity.LEGENDARY, 7, 5))
    deck1.add_card(ArtifactCard('Mana Crystal',
                                2, Rarity.RARE, 3, '+1 mana per turn'))
    deck1.add_card(SpellCard('Lightning Bolt',
                             3, Rarity.COMMON, 'Deal 3 damage to target'))

    print(f"Deck stats: {deck1.get_deck_stats()}")

    # Drawing and playing cards:
    print("\nDrawing and playing cards:")

    deck1.shuffle()

    while True:
        try:
            card = (deck1.draw_card())
            print(f"\nDrew: {card.name}"
                  f"({card.__class__.__name__.replace('Card', '')})")
            game_state: Dict[str, Any] = {'player_mana': 10}
            print(f"Play result: {card.play(game_state)}")
        except ValueError:
            break
    print("\nPolymorphism in action: "
          "Same interface, different card behaviors!")


if __name__ == "__main__":
    main()
