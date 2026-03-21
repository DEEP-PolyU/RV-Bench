import random
from collections import Counter
from typing import List

class Question():

    def initialization(self):
        # Initialize the inventory and orders within a reasonable range
        self.inv = [random.randint(1, 6) for _ in
                    range(random.randint(2, 6))]  # Inventory: 2 to 6 balls, each with value 1 to 6
        # Ensure orders does not exceed total available balls
        total_balls = sum(self.inv)
        self.orders = random.randint(1, max(1, total_balls))

    def maxProfit(self, inv: List[int], orders: int) -> int:
        # Solution function to calculate the maximum profit
        arr = sorted(Counter(inv).items(), reverse=True) + [(0, 0)]
        ans, ind, width = 0, 0, 0

        while orders > 0:
            width += arr[ind][1]
            sell = min(orders, width * (arr[ind][0] - arr[ind + 1][0]))
            whole, remainder = divmod(sell, width)
            ans += width * (whole * (arr[ind][0] + arr[ind][0] - (whole - 1))) // 2 + remainder * (arr[ind][0] - whole)
            orders -= sell
            ind += 1
        return ans % 1_000_000_007

    def solution(self):
        # Compute the maximum profit using the provided solution code
        return self.maxProfit(self.inv, self.orders)

    def generation(self):
        question = f"You have an inventory of colored balls, where the value of each ball is represented by the list {self.inv}. " \
                   f"You need to sell {self.orders} balls. Each time you sell a ball, its value decreases by 1. " \
                   f"What is the maximum profit you can achieve?"
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
