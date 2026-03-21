""" 
Each row of the Misty Moon Amphitheater has 33 seats.  Rows 12 through 22 are reserved for a youth club.  How many seats are reserved for this club?

There are $22 - 12 + 1 = 11$ reserved rows. Because there are 33 seats in each row, there are $(33)(11) = \\boxed{363}$ reserved seats.
"""
# Q405.py
import random

# S4.
class Question:
    def initialization(self):
        self.start_row = random.randint(1, 20)  # 开始行
        self.end_row = self.start_row + random.randint(1, 20)     # 结束行
        self.seats_per_row = random.randint(20, 40)  # 每行座位数

    def solution(self):
        reserved_rows = self.end_row - self.start_row + 1
        reserved_seats = self.seats_per_row * reserved_rows
        return reserved_seats

    def generation(self):
        reserved_seats = self.solution()
        question = (f"Each row of the Misty Moon Amphitheater has {self.seats_per_row} seats. "
                    f"Rows {self.start_row} through {self.end_row} are reserved for a youth club. "
                    f"How many seats are reserved for this club?")
        answer = f"{reserved_seats}"
        return {"Question": question, "Answer": answer}

object = Question()
object.initialization()
print(object.generation())