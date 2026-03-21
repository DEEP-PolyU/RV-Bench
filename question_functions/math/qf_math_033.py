# Q799.py
"""
Question
"What is $1 + 2 + 3 + \\cdots + 98 + 99 + 100$?"
Solution
"For all $n$, $1 + 2 + \\dots + n = n(n + 1)/2$, so $1 + 2 + \\dots + 100 = 100 \\cdot 101/2 = \\boxed{5050}$."
"""
from random import *

# S2.
class Question:
   
    def initialization(self):
        self.s = randint(1, 20)
        self.t = randint(60, 100) + self.s

    def solution(self):
        return (self.s+self.t) * (self.t-self.s+1) // 2

    def generation(self):
        question = f"What is ${self.s} + {self.s+1} + {self.s+2} + \\cdots + {self.t-2} + {self.t-1} + {self.t}$?"
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())