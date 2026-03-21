import random
from collections import defaultdict

class Question():

    def initialization(self):
        # Initialize the range of ball numbers (lowLimit and highLimit)
        # lowLimit: 1 to 20, highLimit: 10 to 30
        self.lowLimit = random.randint(1, 20)  # Lower limit between 1 and 20
        self.highLimit = random.randint(10, 30)  # Upper limit between 10 and 30

        # Ensure highLimit is greater than or equal to lowLimit
        if self.highLimit < self.lowLimit:
            self.highLimit = self.lowLimit + random.randint(1, 10)  # Adjust highLimit if necessary

    def numberSum(self, number: int) -> int:
        # Helper function to calculate the sum of digits of a number
        sum1 = 0
        while number:
            sum1 += number % 10
            number = number // 10
        return sum1

    def solution(self):
        # Create a hashmap to store the count of balls in each box
        hashMap = defaultdict(int)

        # Iterate through the range of ball numbers
        for i in range(self.lowLimit, self.highLimit + 1):
            # Calculate the sum of digits for the current number
            hash_val = self.numberSum(i)
            # Increment the count for the corresponding box
            hashMap[hash_val] += 1

        # Find the maximum number of balls in any box
        return max(hashMap.values())

    def generation(self):
        self.initialization()
        question = f"You are given a range of ball numbers from {self.lowLimit} to {self.highLimit}. " \
                   f"Each ball is placed in a box labeled with the sum of its digits. " \
                   f"What is the maximum number of balls in any box?"
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}