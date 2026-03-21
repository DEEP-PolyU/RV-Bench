""" 
Anna has 7 peaches and Dana has 9 peaches. Both of them divide their peaches up into meals. Anna divides her 7 peaches into 20 meals of equal size. Dana divides his peaches evenly into meals of 0.36 peaches per meal. Who has larger meals?

Anna's meals are each $\\frac{7}{20}$ peaches. Converting this into a decimal, we need to multiply the numerator and denominator by 5. Doing so, we get \\[\\frac{7}{20} \\cdot \\frac{5}{5} = \\frac{7 \\cdot 5}{20 \\cdot 5} = \\frac{35}{100} = 0.35\\]Because 0.35 < 0.36, $\\boxed{\\text{Dana}}$ has larger meals.
"""
import random
# S3
class Question:

    def initialization(self):
        self.peacheA = random.randint(5, 30)
        self.mealA = random.randint(1, self.peacheA)
        self.personB_peaches_per_meal = round(random.uniform(0, self.peacheA), 2)

    def solution(self):
        peacheA_per_meal = self.peacheA / self.mealA
        if peacheA_per_meal > self.personB_peaches_per_meal:
            return "Person A"
        elif peacheA_per_meal < self.personB_peaches_per_meal:
            return "Person B"
        else:
            return "Both have the same size meals"

    def generation(self):
        question = f"Person A has {self.peacheA} peaches and divides them into {self.mealA} meals of equal size. " \
                   f"Person B divides his peaches into meals of {self.personB_peaches_per_meal} peaches per meal. " \
                   f"Who has larger meals?"
        answer = self.solution()
        return {"Question": question, "Answer": answer}

object = Question()
object.initialization()
print(object.generation())

