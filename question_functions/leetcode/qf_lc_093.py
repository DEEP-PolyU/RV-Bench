import random

class Question():

    def initialization(self):
        # Randomly generate the purchase amount between 1 and 100
        self.purchase_amount = random.randint(1, 100)
        self.initial_balance = 100  # Fixed initial balance as per the problem statement

    def solution(self):
        # Round the purchase amount to the nearest 10
        rounded_amount = ((self.purchase_amount - 5) // 10) * 10 + 10
        # Calculate the remaining balance
        remaining_balance = self.initial_balance - rounded_amount
        return remaining_balance

    def generation(self):
        # Generate the problem statement and calculate the answer
        question = (
            f"Suppose you have an initial balance of {self.initial_balance} dollars. "
            f"If you make a purchase of {self.purchase_amount} dollars, "
            "the amount will be rounded to the nearest multiple of 10 dollars. "
            "What will your remaining balance be after the purchase?"
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
