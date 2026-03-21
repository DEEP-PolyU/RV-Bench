import random

class Question():

    def initialization(self):
        # Generate a random length for the prices array within a reasonable range
        self.length = random.randint(2, 10)  # Length of prices array: 2 to 20
        # Generate a random prices array with values within a reasonable range
        self.prices = [random.randint(1, 100) for _ in range(self.length)]

    def getDescentPeriods(self, prices):
        ans = dp = 1
        for i in range(1, len(prices)):
            if prices[i] == prices[i - 1] - 1:
                dp = dp + 1
            else:
                dp = 1
            ans = ans + dp
        return ans

    def solution(self):
        return self.getDescentPeriods(self.prices)

    def generation(self):
        question = (
            f"Given an array of stock prices {self.prices}, count the number of smooth descent periods. "
            f"A smooth descent period is a sequence of consecutive days where the price decreases by exactly 1 each day. "
            f"Return the total number of such periods."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
