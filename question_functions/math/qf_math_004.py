"""
If the fourth term of an arithmetic sequence is $200$ and the eighth term is $500$, 
what is the sixth term?

The sixth term is exactly halfway between the fourth and the eighth in the arithmetic sequence, 
so it is the average of the two terms. Therefore, the sixth term is $(200 + 500)/2 = \\boxed{350}$.  We also could have found the common difference by noting that there are four steps between the fourth term and the eighth term.  So, if $d$ is the common difference, we have $4d = 500-200 = 300$. Therefore, we find $d=75$.  The sixth term is two steps after the fourth, or $200 + 2d = \\boxed{350}$.
"""

# S2.
import random
class Question():
    def initialization(self):
        self.term4 = random.randint(1, 200)
        self.term8 = random.randint(self.term4 , 500)

        self.original_problem = "If the fourth term of an arithmetic sequence is $200$ and the eighth term is $500$, what is the sixth term?"
    
    def solution(self):
        # Known values

        # Solve for the common difference (d)
        d = (self.term8 - self.term4) / (8 - 4)  # Difference between terms divided by their indices difference

        # Solve for the first term (a)
        a = self.term4 - 3 * d  # Rearrange the formula for the 4th term

        # Calculate the 6th term
        term6 = a + 5 * d

        term61 = term6 + 1e-10
        term62 = term6 - 1e-10
        return "{:.1f}".format(term61) + "; " + "{:.1f}".format(term62)


    def generation(self):
        question = f"If the fourth term of an arithmetic sequence is ${self.term4}$ and the eighth term is ${self.term8}$, what is the sixth term? Only final answer should be rounded to one decimal places but intermediate results should not."
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())