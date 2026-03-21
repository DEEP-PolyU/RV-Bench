import random

class Question():

    def initialization(self):
        self.N = random.randint(1, 10)

    def solution(self):
        return self.N % 2 == 0

    def generation(self):
        question = (
            f"Alice and Bob take turns playing a game, with Alice starting first. Initially, there is a number N = {self.N} on the board. "
            "On each player's turn, they must choose a divisor x of the current number N such that 1 <= x < N and replace N with N - x. "
            "The player who cannot make a move loses the game. Will Alice win the game if both play optimally? "
            "Answer True if Alice win the game, else answer False."
        )
        answer = "True" if self.solution() else "False"
        return {"Question": question, "Answer": answer}
