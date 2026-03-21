""" 
In how many ways can 6 girls and 2 boys sit in a row if the 2 boys insist on sitting next to each other?

We can consider the two boys as one person, arrange the ``seven'' people first, then arrange the 2 boys.  So the number of seating arrangements in which the boys sit together is $7!\\times 2!=\\boxed{10,\\!080}$.
"""
# Q484.py
import random
import math
# S5.
class Question:
    def initialization(self):
        self.girls = random.randint(1, 10)              # 女孩的数量
        self.total_boys = random.randint(6, 10)      # 总男孩的数量
        self.boys_together = self.total_boys - random.randint(1, 5)  # 要求坐在一起的男孩数量

    def solution(self):
        remaining_boys = self.total_boys - self.boys_together
        
        # Total units to arrange: 1 (block of boys_together) + remaining_boys + girls
        total_units = 1 + remaining_boys + self.girls
        arrangements = math.factorial(total_units)
        arrangements_within_block = math.factorial(self.boys_together)
        
        # Total number of arrangements
        total_arrangements = arrangements * arrangements_within_block
        
        return total_arrangements
    
    def generation(self):
        arrangements = self.solution()
        question = (f"In how many ways can {self.girls} girls and {self.total_boys} boys sit in a row "
                    f"if {self.boys_together} boys insist on sitting next to each other?")
        answer = f"{arrangements}"
        return {"Question": question, "Answer": answer}

object = Question()
object.initialization()
print(object.generation())