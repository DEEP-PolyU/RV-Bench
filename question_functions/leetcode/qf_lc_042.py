import random

class Question():

    def initialization(self):
        # Initialize the number of teams (n) within a reasonable range
        self.n = random.randint(2, 15)  # n between 2 and 20

    def numberOfMatches(self, n: int) -> int:
        # Solution function to calculate the number of matches
        ans = 0
        while n > 1:
            if n % 2 == 0:
                ans += n // 2
                n = n // 2
            else:
                ans += (n - 1) // 2
                n = ((n - 1) // 2) + 1
        return ans

    def solution(self):
        # Compute the number of matches using the provided solution code
        return self.numberOfMatches(self.n)

    def generation(self):
        self.initialization()
        question = f"In a single-elimination tournament with {self.n} teams, each match results in one team advancing and the other being eliminated. " \
                   f"How many matches are played in total until a winner is determined?"
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}