"""
If $\\tan x+\\tan y=4$ and $\\cot x+\\cot y=5$, compute $\\tan (x+y)$.

We have\n\\[\\cot x+\\cot y= \\frac{1}{\\tan x} + \\frac{1}{\\tan y} = \\frac{\\tan x+\\tan y}{\\tan x\\tan y},\\]so $\\frac{4}{\\tan x \\tan y} = 5,$ or $\\tan x\\tan y=\\frac45$.\n\nThus, by the tangent addition formula,\n\\[\\tan (x+y)=\\frac{\\tan x+\\tan y}{1-\\tan x\\tan y}=\\boxed{20}.\\]
"""

# S2
import random
class Question():
    def initialization(self):
        while True:
            self.tan_x_plus_tan_y = random.randint(1, 10)  # Random number between 1 and 10
            self.cot_x_plus_cot_y = random.randint(1, 10)  # Random number between 1 and 10
            if self.tan_x_plus_tan_y != self.cot_x_plus_cot_y:
                break
        self.original_problem = "If $\\tan x+\\tan y=4$ and $\\cot x+\\cot y=5$, compute $\\tan (x+y)$."
    
    def solution(self):
        # Calculate ab (product of tan(x) and tan(y))
        ab = self.tan_x_plus_tan_y / self.cot_x_plus_cot_y

        # Using the formula for tan(x + y):
        tan_x_plus_y = self.tan_x_plus_tan_y / (1 - ab)
        tan_x_plus_y1 = tan_x_plus_y + 1e-10
        tan_x_plus_y2 = tan_x_plus_y - 1e-10

        return "{:.2f}".format(tan_x_plus_y1) + "; " + "{:.2f}".format(tan_x_plus_y2)


    def generation(self):
        question = "If $\\tan x+\\tan y=%d$ and $\\cot x+\\cot y=%d$, compute $\\tan (x+y)$. Only final answer should be rounded to two decimal places but intermediate results should not be rounded." % (self.tan_x_plus_tan_y, self.cot_x_plus_cot_y)
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())

