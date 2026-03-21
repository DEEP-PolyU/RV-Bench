import random
from itertools import accumulate
from bisect import bisect_left
from functools import cache

class Question():
    def initialization(self):
        self.stoneValue = [random.randint(1, 50) for _ in range(random.randint(1, 20))]

    def solution(self):
        sv = [0, *accumulate(self.stoneValue)]

        @cache
        def helper(fro, to):
            if to - fro == 1:
                return 0

            mid = bisect_left(sv, (sv[to] + sv[fro]) // 2)

            dist = res = 0
            explore_more = True
            while explore_more:
                explore_more = False
                for i in  [mid - dist, mid + dist]: 
                    if fro < i <= to:
                        left, right = sv[i] - sv[fro], sv[to] - sv[i]
                        if res // 2 <= left <= right:
                            res = max(res, left + helper(fro, i))
                            explore_more = True
                        if left >= right >= res // 2:
                            res = max(res, right + helper(i, to))
                            explore_more = True
                dist += 1
            return res

        return helper(0, len(self.stoneValue))

    def generation(self):
        question = f"There are several stones arranged in a row, and each stone has an associated value which is an integer given in the array stoneValue = {self.stoneValue}. In each round of the game, Alice divides the row into two non-empty rows (i.e. left row and right row), then Bob calculates the value of each row which is the sum of the values of all the stones in this row. Bob throws away the row which has the maximum value, and Alice's score increases by the value of the remaining row. If the value of the two rows are equal, Bob lets Alice decide which row will be thrown away. The next round starts with the remaining row. The game ends when there is only one stone remaining. Alice's score is initially zero. Answer the maximum score that Alice can obtain."
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
