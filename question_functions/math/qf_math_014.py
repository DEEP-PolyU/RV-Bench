""" 
How many integers between 200 and 300 are perfect squares?

Let $m$ be a positive integer. $200\\le m^2\\le300\\Rightarrow 15\\le m\\le17$. Therefore, exactly $\\boxed{3}$ integers ($15^2$, $16^2$, and $17^2$) are perfect squares between 200 and 300.
"""
import math
import random
# S3
class Question:
    def initialization(self):
        # Define the range
        self.lower_bound = random.randint(100, 800)
        self.upper_bound = random.choice([self.lower_bound + 100, self.lower_bound + 200])

    def solution(self):
        # Find the square roots of the bounds
        lower_sqrt = math.ceil(math.sqrt(self.lower_bound))
        upper_sqrt = math.floor(math.sqrt(self.upper_bound))
        
        # Count the integers between these square roots
        count = upper_sqrt - lower_sqrt + 1
        return count

    def generation(self):
        # Generate the problem statement
        question = f"How many integers between {self.lower_bound} and {self.upper_bound} are perfect squares?"
        
        answer = self.solution()
        return {"Question": question, "Answer": f"{answer}"}

object = Question()
object.initialization()
print(object.generation())

