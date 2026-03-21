""" 
The domain of the function $p(x) = x^2 + 4x + 4$ is $(-\\infty,\\infty)$. What is the range?

Notice that $p(x) = (x+2)^2$. The square of any real number is nonnegative, so we have $p(x)\\ge 0$ for all real $x$.\n\nGiven any $y\\ge 0$, we can in fact achieve $p(x)=y$ by setting $x=\\sqrt{y}-2$ (or $x=-\\sqrt{y}-2$), so the range of $p(x)$ is all nonnegative reals, or $\\boxed{[0,\\infty)}$.
"""
# Q495.py
import random

# S5.
class Question:
    def initialization(self):
        self.a = random.randint(1, 10)  
        self.b = random.randint(1, 10)  
        self.c = random.randint(1, 10)  

    def solution(self):
        
        vertex_y = -(self.b ** 2) / (4 * self.a) + self.c 
        return "{:.2f}".format(vertex_y)

    def generation(self):
        vertex_y = self.solution()
        question = f"The domain of the function $p(x) = {self.a}x^2 + {self.b}x + {self.c}$ is $(-\\infty,\\infty)$. What is the range? Only final answer should be rounded to two decimal places but intermediate results should not be rounded."
        answer = "[%s,\\infty)" % (str(vertex_y)) # [0,\\infty)
        return {"Question": question, "Answer": answer}

object = Question()
object.initialization()
print(object.generation())