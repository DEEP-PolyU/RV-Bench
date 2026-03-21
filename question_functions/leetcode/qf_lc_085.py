import random

class Question():

    def initialization(self):
        self.children = random.randint(2, 10)
        self.money = random.randint(self.children, 8 * self.children)

    def solution(self):
        money = self.money
        children = self.children

        money -= children

        if money < 0:
            return -1

        count_8_dollars = min(money // 7, children)

        remaining_money = money - count_8_dollars * 7

        if count_8_dollars == children - 1 and remaining_money == 3:
            count_8_dollars -= 1
        elif count_8_dollars == children and remaining_money > 0:
            count_8_dollars -= 1
        elif count_8_dollars > children:
            count_8_dollars = children - 1

        return count_8_dollars

    def generation(self):
        question = (
            f"You have {self.money} dollars to distribute among {self.children} children. "
            f"The distribution must satisfy the following rules:\n"
            f"1. All money must be distributed.\n"
            f"2. Each child receives at least 1 dollar.\n"
            f"3. No child receives 4 dollars.\n"
            f"Determine the maximum number of children who can receive exactly 8 dollars."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}