# Q714.py
"""
Question
"Raymond normally has a snack consisting of ten 12-calorie crackers. How many 20-calorie cookies would he have to eat to consume the same number of calories?"
Solution
"Raymond consumes a total of $10\\cdot12=120$ calories at snack. If he eats $c$ cookies, he would get $20c$ calories, so since he needs this to equal 120, he must eat $c=120/20=\\boxed{6}$ cookies."
"""
from random import *

# S2.
class Question:
   
    def initialization(self):
        self.coef1 = choice(["James", "Olivia", "William", "Emma", "Alexander", "Sophia", "Benjamin", "Isabella", "Daniel", "Mia"])
        self.coef2 = randint(6, 20)
        self.coef3 = choice(["two", "four", "six", "eight", "ten"])
        self.coef3_dict = {"two": 2, "four": 4, "six": 6, "eight": 8, "ten": 10}
        self.coef4 = self.coef3_dict[self.coef3] * self.coef2 // 2

    def solution(self):
        return self.coef3_dict[self.coef3] * self.coef2 // self.coef4

    def generation(self):
        question = f"{self.coef1} normally has a snack consisting of {self.coef3} {self.coef2}-calorie crackers. How many {self.coef4}-calorie cookies would he have to eat to consume the same number of calories?"
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())
