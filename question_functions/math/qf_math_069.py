"""
Catherine has 6 gallons of milk and uses 26/5 gallons to make cookies. What fraction of a gallon does she have left?

We want to subtract 26/5 from 6. To do this, we get a common denominator of 5. We get \\[\n6-\\frac{26}{5} = \\frac{30}{5}-\\frac{26}{5}=\\frac{30-26}{5}=\\boxed{\\frac{4}{5}}.\n\\]
"""

from fractions import Fraction
import random

class Question():
    def initialization(self):
        self.initial_milk = random.randint(5, 10)
        self.milk_used = Fraction(random.randint(1, 20),random.randint(5, 10))

        self.original_problem = "Catherine has 6 gallons of milk and uses 26/5 gallons to make cookies. What fraction of a gallon does she have left?"

    def solution(self):

        # Calculate remaining milk
        remaining_milk = Fraction(self.initial_milk) - self.milk_used
        if remaining_milk.denominator == 1:
            answer = remaining_milk.numerator
        else:
            answer = '\\frac{%d}{%d}' % (remaining_milk.numerator, remaining_milk.denominator)

        return answer


    def generation(self):
        # question = f"Catherine has {self.initial_milk} gallons of milk and uses {self.milk_used} gallons to make cookies. What fraction of a gallon does she have left?"
        question = f"Catherine has {self.initial_milk} gallons of milk and uses {self.milk_used} gallons to make cookies. How much milk does she have left? Express in the form of integer or fraction (but do not use mixed fractions)."
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())