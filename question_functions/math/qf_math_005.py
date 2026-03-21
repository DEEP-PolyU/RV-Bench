""" 
A Senate committee has 5 Democrats and 5 Republicans.  In how many distinguishable ways can they sit around a circular table if all the members of each party all sit next to each other?  (If the table is rotated, it should be counted as the same seating.)

Choose any 5 consecutive seats in which to place the Democrats -- it doesn't matter which 5 consecutive seats that we choose, since we can rotate the table.  Then there are $5!$ ways to place the Democrats in their seats, and $5!$ ways to place the Republicans in their seats, for a total of $5! \\times 5! = \\boxed{14,\\!400}$ arrangements.
"""

# S4
import math
import random
class Question():
    def initialization(self):
        # Randomly generate the number of Democrats and Republicans
        self.democrats = random.randint(3, 10)  # Random number of Democrats between 3 and 10
        self.republicans = random.randint(3, 10)  # Random number of Republicans between 3 and 10

    def solution(self):
        # Step 1: Treat each party as a block, so there are 2 blocks (Democrats and Republicans)
        # Blocks can be arranged in (2-1)! ways since it's a circular table
        block_arrangements = math.factorial(2 - 1)

        # Step 2: Within each block, arrange the members of the party
        democrat_arrangements = math.factorial(self.democrats)
        republican_arrangements = math.factorial(self.republicans)

        # Total distinguishable arrangements
        total_ways = block_arrangements * democrat_arrangements * republican_arrangements
        return total_ways

    def generation(self):
        question = f"A Senate committee has {self.democrats} Democrats and {self.republicans} Republicans.  In how many distinguishable ways can they sit around a circular table if all the members of each party all sit next to each other?  (If the table is rotated, it should be counted as the same seating.)"
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())