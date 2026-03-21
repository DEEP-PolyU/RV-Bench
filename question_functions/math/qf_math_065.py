# Q652.py
"""
Question
"Patty ordered a pizza to be delivered. The bill was $\\$$12.00. Patty pays $\\$$15 and tells the delivery person to keep the change as a tip. What percent tip did she give?"
Solution
"The tip was $15 - 12 = 3$ dollars, which is $\\boxed{25}$ percent of 12."
"""
from random import *

# S2.
class Question:
   
    def initialization(self):
        self.coef1 = randint(20, 40)
        self.coef2 = randint(1, 10)

    def solution(self):
        percentage = (self.coef2 / self.coef1) * 100
        percentage1 = percentage + 1e-10
        percentage2 = percentage - 1e-10
        return "{:.2f}".format(percentage1) + "; " + "{:.2f}".format(percentage2)

    def generation(self):
        question = f"Patty ordered a pizza to be delivered. The bill was $\\$${self.coef1}.00. Patty pays $\\$${self.coef1+self.coef2} and tells the delivery person to keep the change as a tip. What percent tip did she give? Only final answer should be rounded to two decimal places but intermediate results should not be rounded."
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())
