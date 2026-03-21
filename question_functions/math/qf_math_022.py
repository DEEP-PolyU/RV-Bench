""" 
In a 8 fluid ounce bottle of Vitamin Water, there are 125 calories. How many calories would be contained in a 12 fluid ounce bottle? Express your answer in decimal form.

We know that there are 125 calories in 8 fluid ounces of Vitamin Water, so we can set up the proportion $\\frac{125}{8}=\\frac{x}{12}$, where $x$ is the number of calories contained in a 12 fluid ounce bottle. Solving for $x$, we find that $x=\\left(\\frac{125}{8}\\right)(12)=\\boxed{187.5}$ calories.
"""
# S3
import math
import random
class Question():
    def initialization(self):
        self.calories_per_8_oz = random.randint(100, 200)

    def solution(self):
        fluid_ounces = 12
        calories_per_ounce = self.calories_per_8_oz / 8
        calories_in_12_oz = calories_per_ounce * fluid_ounces
        if calories_in_12_oz == int(calories_in_12_oz):
            answer = int(calories_in_12_oz)
        else:
            answer = calories_in_12_oz
        return answer

    def generation(self):
        question = f"In a 8 fluid ounce bottle of Vitamin Water, there are {self.calories_per_8_oz} calories. How many calories would be contained in a 12 fluid ounce bottle? Express your answer in decimal form."
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())