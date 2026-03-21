""" 
What fraction of 2 feet is 3 inches? Express your answer as a common fraction.

Since 2 feet is $2\\cdot12=24$ inches, 3 inches is $3\/24=\\boxed{\\frac{1}{8}}$ of 2 feet.
"""
import math
import random

class Question():
    def initialization(self):
        self.inches = random.randint(1, 100)
        self.feet = random.randint(1, 100)
    def solution(self):
        total_inches = self.feet * 12

        fraction = self.inches / total_inches

        gcd = math.gcd(self.inches, total_inches)
        simplified_numerator = self.inches // gcd
        simplified_denominator = total_inches // gcd
        answer = "\\frac{%d}{%d}" % (simplified_numerator, simplified_denominator)
        return answer


    def generation(self):
        question = f"What fraction of {self.feet} feet is {self.inches} inches? Express your answer as a common fraction."
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())


