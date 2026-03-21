""" 
Triangle $AXY$ is similar to triangle $ZBC$. If $AX = 6$ cm, $ZB = 18$ cm and $ZC = 63$ cm, what is the length of segment $AY$, in centimeters?

Because they are similar, $\\frac{AX}{ZB} = \\frac{AY}{ZC}$, therefore, $\\frac{1}{3} = \\frac{AY}{63} \\rightarrow AY = \\boxed{21}$
"""
# Q479.py
import random

# S5.
class Question:
    def initialization(self):
        self.ax = random.randint(1, 100)  
        self.zb = random.randint(1, 100)  
        self.zc = random.randint(1, 100) 

    def solution(self):
        ay = (self.ax / self.zb) * self.zc
        return "{:.2f}".format(ay)

    def generation(self):
        ay = self.solution()
        question = (f"Triangle $AXY$ is similar to triangle $ZBC$. If $AX = {self.ax}$ cm, "
                    f"$ZB = {self.zb}$ cm and $ZC = {self.zc}$ cm, what is the length of segment $AY$, in centimeters?"
                    "Only final answer should be rounded to two decimal places but intermediate results should not be rounded.")
        answer = ay
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())