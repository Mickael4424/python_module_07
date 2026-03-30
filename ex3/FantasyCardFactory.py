from ex0.Card import Card, Rarity
from ex0.CreatureCard import CreatureCard
from ex1.SpellCard import SpellCard
from ex1.ArtifactCard import ArtifactCard
from ex3.CardFactory import CardFactory
from typing import List, Dict, Union
import random


class FantasyCardFactory(CardFactory):

    def create_creature(self, name_or_power:
                        Union[str | int | None] = None) -> Card:
        choice_name = random.choice(["Dragon", "Goblin"])
        choice_cost = random.choice([5, 6])
        choice_rarity = random.choice([Rarity.LEGENDARY, Rarity.EPIC,
                                       Rarity.COMMON, Rarity.RARE])
        choice_attack = random.choice([6, 7])
        choice_health = random.choice([5, 6, 7])
        return CreatureCard(choice_name, choice_cost,
                            choice_rarity, choice_attack, choice_health)

    def create_spell(self, name_or_power:
                     Union[str | int | None] = None) -> Card:
        choice_name = random.choice(["Fireball", "Lightning Bolt"])
        choice_cost = random.choice([3, 4])
        choice_rarity = random.choice([Rarity.LEGENDARY, Rarity.EPIC,
                                       Rarity.COMMON, Rarity.RARE])
        return SpellCard(choice_name, choice_cost,
                         choice_rarity, "damage")

    def create_artifact(self, name_or_power:
                        Union[str | int | None] = None) -> Card:
        choice_name = random.choice(["Mana Ring", "Sword Of Power",
                                     "Shield Of Resilience"])
        choice_rarity = random.choice([Rarity.LEGENDARY, Rarity.EPIC,
                                       Rarity.COMMON, Rarity.RARE])
        return ArtifactCard(choice_name, 2, choice_rarity, 3, "+1 mana")

    def create_themed_deck(self, size: int) -> List[Card]:
        deck = []
        for _ in range(size):
            choice = random.choice(["creature", "spell", "artifact"])
            if choice == "creature":
                deck.append(self.create_creature())
            elif choice == "spell":
                deck.append(self.create_spell())
            elif choice == "artifact":
                deck.append(self.create_artifact())
        return deck

    def get_supported_types(self) -> Dict[str, List[str]]:
        return {
            "creatures": ["dragon", "goblin"],
            "spells": ["fireball", "lightning_bolt"],
            "artifacts": ["mana_ring", "sword_of_power",
                          "shield_of_resilience"]
        }
