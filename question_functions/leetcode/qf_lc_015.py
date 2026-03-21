import random
import math

class Question():

    def initialization(self):
        self.array_length = random.randint(2, 5)
        self.array = [random.randint(1, 30) for _ in range(self.array_length)]

    def solution(self):
        def compute_gcd(a, b):
            while b:
                a, b = b, a % b
            return a

        gcd = self.array[0]
        for num in self.array:
            gcd = compute_gcd(gcd, num)
            if gcd == 1:
                break
        return gcd == 1

    def generation(self):
        question = (f"Given an array of integers {self.array}, determine if it is a good array. An array is good if the "
                    f"greatest common divisor (GCD) of all its elements is 1. "
                    f"Answer True if the array is good otherwise answer False.")
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
