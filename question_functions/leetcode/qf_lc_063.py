import random

class Question():

    def initialization(self):
        # Generate a random length for the colors string within a reasonable range
        self.length = random.randint(3, 10)  # Length of colors string: 3 to 20
        # Generate a random colors string consisting of 'A' and 'B'
        self.colors = ''.join(random.choice(['A', 'B']) for _ in range(self.length))

    def winnerOfGame(self, colors):
        alice_score = 0
        bob_score = 0

        # Iterate through the colors, excluding the edge pieces
        for i in range(1, len(colors) - 1):
            current_color = colors[i]
            prev_color = colors[i - 1]
            next_color = colors[i + 1]

            # Check if Alice can make a move here
            if current_color == 'A' and prev_color == 'A' and next_color == 'A':
                alice_score += 1  # Alice can remove 'A'

            # Check if Bob can make a move here
            elif current_color == 'B' and prev_color == 'B' and next_color == 'B':
                bob_score += 1  # Bob can remove 'B'

        # Determine the winner based on the scores
        return alice_score > bob_score

    def solution(self):
        return self.winnerOfGame(self.colors)

    def generation(self):
        question = (
            f"Given a string of colors {self.colors}, determine the winner of the game. "
            f"Alice and Bob take turns removing pieces from the string. "
            f"A player can only remove a piece if both of its neighbors are the same color as the piece being removed. "
            f"Alice starts first. Return True if Alice wins, otherwise return False."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
