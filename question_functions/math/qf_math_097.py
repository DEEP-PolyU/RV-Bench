""" 
I have twenty balls numbered 1 through 20 in a bin.  In how many ways can I select 2 balls, if the order in which I draw them doesn't matter?

If the order the balls are selected matters, there are 20 choices for the first selection and 19 choices for the second selection.  However, $20\\cdot 19$ counts each pair of balls twice, once for each possible order in which they can be selected.  So, we must divide by $2$, , to get $\\dfrac{20 \\times 19}{2} = \\boxed{190}$.
"""


# S2
import math
import random
class Question():
    def initialization(self):
        self.n = random.randint(5, 50)
        self.k = random.randint(1, self.n)

    def solution(self):
        combinations = math.comb(self.n, self.k)
        return combinations


    def generation(self):
        question = f"I have twenty balls numbered 1 through {self.n} in a bin.  In how many ways can I select {self.k} balls, if the order in which I draw them doesn't matter?"
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}


object = Question()
object.initialization()
print(object.generation())