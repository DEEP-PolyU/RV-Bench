""" 
A number $x$ is 3 larger than its reciprocal.  What is the value of $\\left(x-\\frac{1}{x}\\right)^4$?
The sentence is telling us, in algebra,  $$x=3+\\frac{1}{x}$$ A more useful form for us is $$x-\\frac{1}{x}=3$$ From there, we can bring both sides to the fourth power: $$\\left(x-\\frac{1}{x}\\right)^4=\\boxed{81}$$
"""

import random
import math 

# S3
class Question:
    def initialization(self):
        self.power = random.randint(1, 5)
        self.difference = random.randint(1, 10) 

    def solution(self):
        result = self.difference ** self.power
        return result

    def generation(self):
        question = "A number $x$ is %d larger than its reciprocal. What is the value of $\\left(x-\\frac{1}{x}\\right)^%d$?" % (self.difference, self.power)
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())
