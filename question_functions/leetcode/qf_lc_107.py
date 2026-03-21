import random
from math import gcd
from functools import reduce
from collections import Counter

class Question():

    def initialization(self):
        self.deck_size = random.randint(4, 12)

        self.deck = [random.randint(1, 5) for _ in range(self.deck_size)]

    def solution(self):
        card_counts = Counter(self.deck).values()

        return reduce(gcd, card_counts) >= 2

    def generation(self):
        question = (
            f"You are given a deck of cards represented as {self.deck}. "
            f"Can the deck be evenly divided into groups of size X (X ≥ 2) where each group contains exactly the same card values? "
            f"Answer True if possible; otherwise, answer False."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
