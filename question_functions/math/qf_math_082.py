""" 
Four typists can type a total of 600 memos in three days. At that rate, how many memos can three typists type in one day?

If four typists can type 600 memos in three days, they can type 200 memos in one day. Three typists can type $3\/4$ of the memos in one day, or $200\\cdot \\frac{3}{4}=\\boxed{150}$ memos.
"""
import random

class Question():
    def initialization(self):
        self.typists_count = random.randint(1, 10)
        self.work_for_one = random.randint(100, 300)
        self.total_memos = self.typists_count * self.work_for_one

    def solution(self):
        memos_per_day = self.total_memos / 3
        memos_per_typist = memos_per_day / self.typists_count
        total_memos_three_typists = memos_per_typist * 3
        return int(total_memos_three_typists)

    def generation(self):
        question = f"{self.typists_count} typists can type a total of {self.total_memos} memos in three days. At that rate, how many memos can three typists type in one day?"
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())