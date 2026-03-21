""" 
In how many ways can we seat 6 people at a round table if John and Sam insist on sitting next to each other? (Two seatings are equivalent if one is a rotation of the other.)

To take care of rotations, we can fix John at the topmost seat.  We then have two choices for Sam: either side of John. The other four may sit anywhere in the other four seats. Thus there are $2\\times 4! = \\boxed{48}$ ways.
"""
# S4
import math
import random
class Question():
    def initialization(self):
        # Randomly generate the number of people (must be at least 2 to have John and Sam)
        self.num_people = random.randint(4, 20)

    def solution(self):
        # Step 1: We treat John and Sam as a block
        # There are (num_people - 1) objects to arrange in a circular way (the John-Sam block and other people)
        circular_arrangements = math.factorial(self.num_people - 1 - 1)  # (num_people-1-1)! for circular arrangement

        # Step 2: Inside the block, John and Sam can switch seats
        internal_arrangements = 2  # 2 ways to arrange John and Sam inside the block

        # Total ways
        total_ways = circular_arrangements * internal_arrangements
        return total_ways

    def generation(self):
        question = f"In how many ways can we seat {self.num_people} people at a round table if John and Sam insist on sitting next to each other? (Two seatings are equivalent if one is a rotation of the other.)"
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())