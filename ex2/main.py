from ex2.EliteCard import EliteCard
from ex2.Combatable import Combatable
from ex2.Magical import Magical
from ex0.Card import Card, Rarity


def main() -> None:

    print("\n=== DataDeck Ability System ===")

    print("\nELiteCard capabilities")
    print("- Card:", [m for m in dir(Card) if not m.startswith("_")])
    print("- Combatable:", [m for m in dir(Combatable)
                            if not m.startswith("_")])
    print("- Magical:", [m for m in dir(Magical) if not m.startswith("_")])

    card = EliteCard("Arcane Warrior", 5, Rarity.EPIC, 5, 10, 5)

    print("\nPlaying Arcane Warrior (Elite Card):")
    card.play({'player_mana': 6})

    print("\nCombat phase:")

    attack_result = card.attack("Ennemy")
    print(f"Attack result: {attack_result}")

    defense_result = card.defend(4)
    print(f"Defense result: {defense_result}")

    print("\nMagic phase:")

    spell_result = card.cast_spell("Fireball", ["Ennemy1", "Ennemy2"])
    print(f"Spell cast: {spell_result}")

    mana_result = card.channel_mana(3)
    print(f"Manas channel: {mana_result}")

    print("\nMultiple interface implementation successful!")


if __name__ == "__main__":
    main()
