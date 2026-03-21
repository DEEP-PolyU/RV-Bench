"""
How many multiples of $17$ are greater than $-50$ and less than $50$?

The positive multiples of $17$ that are less than $50$ are $17$ and $34$. There are not any more since $17 \\cdot 3 = 51$, and $51$ is not less than $50$. Then we know that the negative multiples of $17$ that are greater than $-50$ are $-17$ and $-34$. We still have to think about whether $0$ is a multiple of $17$ or not, and it is since $0 = 0 \\cdot 17$ (or because of the more general rule that $0$ is a multiple of every integer).\n\nSo there are $\\boxed{5}$ multiples of $17$ that are greater than $-50$ and less than $50$.
"""
# S3
import random
class Question():
    def initialization(self):
        self.multiple_of = random.randint(1, 20)
        self.original_problem = "How many multiples of $17$ are greater than $-50$ and less than $50$?"
    def solution(self):
        lower_bound = -50
        upper_bound = 50

        # 找到大于-50的最小倍数
        first_multiple = (lower_bound // self.multiple_of) * self.multiple_of
        if first_multiple < lower_bound:
            first_multiple += self.multiple_of

        # 找到小于50的最大倍数
        last_multiple = (upper_bound // self.multiple_of) * self.multiple_of
        if last_multiple > upper_bound:
            last_multiple -= self.multiple_of

        # 计算倍数的数量
        count = (last_multiple - first_multiple) // self.multiple_of + 1

        return count

    def generation(self):
        question = f"How many multiples of ${self.multiple_of}$ are greater than $-50$ and less than $50$?"
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())
