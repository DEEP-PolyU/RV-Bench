# Q644.py
"""
Question
"At Central Middle School the $108$ students who take the AMC 8 meet in the evening to talk about problems and eat an average of two cookies apiece. Walter and Gretel are baking Bonnie's Best Bar Cookies this year. Their recipe, which makes a pan of $15$ cookies, list these items:\n\n$\\bullet$ $1\\frac{1}{2}$ cups of flour\n\n$\\bullet$ $2$ eggs\n\n$\\bullet$ $3$ tablespoons butter\n\n$\\bullet$ $\\frac{3}{4}$ cups sugar\n\n$\\bullet$ $1$ package of chocolate drops.\n\nThey will make only full recipes, no partial recipes.\n\nWalter and Gretel must make enough pans of cookies to supply $216$ cookies. There are $8$ tablespoons in a stick of butter. How many sticks of butter will be needed? (Some butter may be left over, of course.)"
Solution
"Since $216\\div 15=14.4,$ they will have to bake $15$ recipes. This requires $15\\times 3=45$ tablespoons of butter. So, $45\\div\n8=5.625,$ and $\\boxed{6}$ sticks are needed."
"""
from random import *
import math


# S3.
class Question:
   
    def initialization(self):
        self.coef1 = randint(100, 200)
        self.coef2 = randint(10, 20)

        self.coef3 = randint(2, 8)
        self.coef4 = randint(1, 10)
        self.coef5 = randint(3, 10) # critical
        self.coef6 = randint(4, 8)

        self.coef7 = randint(6, 10)
       
    def solution(self):
        recipes = (self.coef1 * 2) / self.coef2
        recipes = math.ceil(recipes)

        return math.ceil(recipes * (self.coef5 / self.coef7))

    def generation(self):
        question = "At Central Middle School the $%d$ students who take the AMC 8 meet in the evening to talk about problems and eat an average of two cookies apiece. James and Kate are baking Bonnie's Best Bar Cookies this year. Their recipe, which makes a pan of $%d$ cookies, list these items:\n\n$\\bullet$ $1\\frac{1}{%d}$ cups of flour\n\n$\\bullet$ $%d$ eggs\n\n$\\bullet$ $%d$ tablespoons butter\n\n$\\bullet$ $\\frac{3}{%d}$ cups sugar\n\n$\\bullet$ $1$ package of chocolate drops.\n\nThey will make only full recipes, no partial recipes.\n\nJames and Kate must make enough pans of cookies. There are $%d$ tablespoons in a stick of butter. How many sticks of butter will be needed? (Some butter may be left over, of course.)" % (self.coef1, self.coef2, self.coef3, self.coef4, self.coef5, self.coef6, self.coef7)
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())
