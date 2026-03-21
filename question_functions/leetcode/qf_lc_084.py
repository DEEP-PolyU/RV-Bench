import random

class Question():

    def initialization(self):
        # Randomly generate values for n and time within the specified range
        self.n = random.randint(3, 6)  # Number of players
        self.time = random.randint(2, 6)  # Time duration

    def solution(self):
        n = self.n
        time = self.time

        # Calculate the player holding the pillow
        chunks = time // (n - 1)
        if chunks % 2 == 0:
            result = (time % (n - 1)) + 1
        else:
            result = n - (time % (n - 1))
        return result

    def generation(self):
        # Generate question and solution
        question = (
            f"There are {self.n} players standing in a circle, and they start passing a pillow clockwise.\n"
            f"Initially, player 1 has the pillow, and the pillow is passed to the next player every second.\n"
            f"The direction alternates every {self.n - 1} seconds (after a full cycle).\n"
            f"Who will have the pillow after {self.time} seconds?"
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
