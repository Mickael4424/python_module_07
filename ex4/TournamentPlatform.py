from ex4.TournamentCard import TournamentCard
from typing import Dict, List, Any, Optional


class TournamentPlatform:
    def __init__(self) -> None:
        self.cards: Dict[str, TournamentCard] = {}
        self.matches_played: int = 0
        self.counter: int = 0

    def register_card(self, card: TournamentCard) -> str:
        card_id: str = f"card_{self.counter}"
        self.cards[card_id] = card
        self.counter += 1
        return card_id

    def create_match(self, card1_id: str, card2_id: str) -> Dict[str, Any]:
        card1: Optional[TournamentCard] = self.cards.get(card1_id)
        card2: Optional[TournamentCard] = self.cards.get(card2_id)
        if not card1 or not card2:
            raise ValueError("Invalid card IDs")
        if card1.attack_power >= card2.attack_power:
            winner = card1
            loser = card2
            winner_id = card1_id
            loser_id = card2_id
        else:
            winner = card2
            loser = card1
            winner_id = card2_id
            loser_id = card1_id
        winner.update_wins(1)
        loser.update_losses(1)
        self.matches_played += 1
        return {
            "winner": winner_id,
            "loser": loser_id,
            "winner_rating": winner.rating,
            "loser_rating": loser.rating
        }

    def get_leaderboard(self) -> List[Dict[str, Any]]:
        sorted_cards = sorted(
            self.cards.items(),
            key=lambda item: item[1].rating,
            reverse=True
        )
        leaderboard: List[Dict[str, Any]] = []
        for card_id, card in sorted_cards:
            leaderboard.append({
                "id": card_id,
                "name": card.name,
                "rating": card.rating,
                "record": f"{card.wins}-{card.losses}"
            })
        return leaderboard

    def generate_tournament_report(self) -> Dict[str, Any]:
        if not self.cards:
            avg_rating = 0
        else:
            avg_rating = sum(card.rating for card
                             in self.cards.values()) / len(self.cards)
        return {
            "total_cards": len(self.cards),
            "matches_played": self.matches_played,
            "avg_rating": int(avg_rating),
            "platform_status": "active"
        }
