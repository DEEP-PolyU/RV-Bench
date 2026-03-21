"""
Evaluate \\[x^4 + x^3y + x^2y^2 + xy^3 + y^4\\]when $x = 5$ and $y = 4$.

We see that the given expression is part of the factorization of $x^5 - y^5$. Since $x - y \\not = 0$, we can write $$x^4 + x^3y + x^2y^2 + xy^3 + y^4 = \\frac{(x-y)(x^4 + x^3y + x^2y^2 + xy^3 + y^4)}{x-y} = \\frac{x^5-y^5}{x-y}.$$Plugging in $x = 5$ and $y = 4$, we get $$\\frac{5^5 - 4^5}{5-4} = 3125 - 1024 = \\boxed{2101}.$$
"""



# S4
import random
class Question():
    def initialization(self):
        self.x = random.randint(1, 10)
        self.y = random.randint(1, 10)

        self.original_problem = "Evaluate \\[x^4 + x^3y + x^2y^2 + xy^3 + y^4\\]when $x = 5$ and $y = 4$."

    def solution(self):
        result = self.x**4 + self.x**3 * self.y + self.x**2 * self.y**2 + self.x * self.y**3 + self.y**4
        return result

    def generation(self):
        question = "Evaluate \\[x^4 + x^3y + x^2y^2 + xy^3 + y^4\\]when $x = %d$ and $y = %d$." % (self.x, self.y)
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}


object = Question()
object.initialization()
print(object.generation())