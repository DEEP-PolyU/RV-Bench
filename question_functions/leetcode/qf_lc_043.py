import random

class Question():

    def initialization(self):
        # Initialize the number of days (n) within a reasonable range
        self.n = random.randint(1, 20)  # n between 1 and 20

    def totalMoney(self, n: int) -> int:
        # Solution function to calculate the total money
        ans = 0
        monday = 1

        while n > 0:
            for day in range(min(n, 7)):
                ans += monday + day

            n -= 7
            monday += 1

        return ans

    def solution(self):
        return self.totalMoney(self.n)

    def generation(self):
        self.initialization()
        question = f"Hercy wants to save money in the Leetcode bank. He starts by putting in $1 on Monday, $2 on Tuesday, $3 on Wednesday, and so on, increasing by $1 each day. " \
                   f"Every subsequent Monday, he increases the base amount by $1 (e.g., the next Monday, he starts with $2 instead of $1). " \
                   f"Given that he saves money for {self.n} days, how much money will he have in total?"
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}