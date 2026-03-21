import random

class Question():

    def initialization(self):
        # Generate a random string with digits and question marks
        self.length = random.randint(2, 8)  # Length of the string: 2 to 10
        self.num = ''.join(random.choice(['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '?']) for _ in range(self.length))

    def sumGame(self, num):
        n = len(num)
        q_cnt_1 = s1 = 0
        for i in range(n // 2):  # get digit sum and question mark count for the first half of `num`
            if num[i] == '?':
                q_cnt_1 += 1
            else:
                s1 += int(num[i])
        q_cnt_2 = s2 = 0
        for i in range(n // 2, n):  # get digit sum and question mark count for the second half of `num`
            if num[i] == '?':
                q_cnt_2 += 1
            else:
                s2 += int(num[i])
        s_diff = s1 - s2  # calculate sum difference and question mark difference
        q_diff = q_cnt_2 - q_cnt_1
        return not (q_diff % 2 == 0 and q_diff // 2 * 9 == s_diff)  # When Bob can't win, Alice wins

    def solution(self):
        return self.sumGame(self.num)

    def generation(self):
        question = (
            f"Given a string {self.num}, determine if Alice can win the sum game. "
            f"Alice and Bob take turns replacing question marks with digits (0-9). "
            f"Alice starts first. The game ends when there are no more question marks. "
            f"Alice wins if the sum of the first half of the string is not equal to the sum of the second half. "
            f"Answer True if Alice can win, otherwise Answer False."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
