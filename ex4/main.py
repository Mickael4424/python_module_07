from typing import List, Dict, Union, Any
from ex0.Card import Rarity
from ex4.TournamentPlatform import TournamentPlatform
from ex4.TournamentCard import TournamentCard


def main() -> None:
    print("\n=== DataDeck Tournament Platform ===")

    platform: TournamentPlatform = TournamentPlatform()

    print("\nRegistering Tournament Cards...")

    fire_dragon: TournamentCard = TournamentCard("Fire Dragon",
                                                 5, Rarity.LEGENDARY, 7, 5)
    ice_wizard: TournamentCard = TournamentCard("Ice Wizard",
                                                4, Rarity.RARE, 5, 6)

    dragon_001: str = platform.register_card(fire_dragon)
    info_dragon_001: Dict[str, Union[int, str]] = fire_dragon.get_rank_info()
    print(f"\n{fire_dragon.name} (ID: dragon_001):")
    print("- Interfaces: [Card, Combatable, Rankable]")
    print("- Rating: ", info_dragon_001["rating"])
    print("- Record: ", info_dragon_001["record"])

    wizard_001: str = platform.register_card(ice_wizard)
    info_wizard_001: Dict[str, Union[int, str]] = ice_wizard.get_rank_info()
    print(f"\n{ice_wizard.name} (ID: wizard_001):")
    print("- Interfaces: [Card, Combatable, Rankable]")
    print("- Rating: ", info_wizard_001["rating"])
    print("- Record: ", info_wizard_001["record"])

    print("\nCreating tournament match...")
    result: Dict[str, Any] = platform.create_match(dragon_001, wizard_001)
    print("Match result:", result)

    print("\nTournament Leaderboard")
    leaderboard: List[Dict[str, Any]] = platform.get_leaderboard()
    for i, entry in enumerate(leaderboard, 1):
        print(f"{i}. {entry['name']} - Rating:"
              f" {entry['rating']} ({entry['record']})")

    print("\nPlatform Report")
    report: Dict[str, Any] = platform.generate_tournament_report()
    print(report)

    print("\nTournament Platform Successfully Deployed!")
    print("All abstract patterns working together harmoniously!")


if __name__ == "__main__":
    main()
