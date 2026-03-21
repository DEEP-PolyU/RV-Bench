import random

class Question():

    def initialization(self):
        # Generate random variables within reasonable ranges
        self.startAt = random.randint(0, 9)  # Starting digit: 0 to 9
        self.moveCost = random.randint(1, 100)  # Move cost: 1 to 100
        self.pushCost = random.randint(1, 100)  # Push cost: 1 to 100
        self.targetSeconds = random.randint(1, 6000)  # Target time: 1 to 6000 seconds

    def minCostSetTime(self, startAt, moveCost, pushCost, targetSeconds):
        def cost(mins, secs):
            s, curr, res = str(mins * 100 + secs), str(startAt), 0
            for ch in s:
                if ch == curr:
                    res += pushCost
                else:
                    res += (pushCost + moveCost)
                    curr = ch
            return res

        maxmins, ans = targetSeconds // 60, float('inf')
        for mins in range(maxmins + 1):
            secs = targetSeconds - mins * 60
            if secs > 99 or mins > 99:
                continue
            ans = min(ans, cost(mins, secs))
        return ans

    def solution(self):
        return self.minCostSetTime(self.startAt, self.moveCost, self.pushCost, self.targetSeconds)

    def generation(self):
        question = (
            f"A microwave has a numeric keypad, and you start at digit {self.startAt}. "
            f"It costs {self.moveCost} to move your finger to another digit and {self.pushCost} to press a digit. "
            f"Given a target cooking time of {self.targetSeconds} seconds, calculate the minimum cost to set the microwave to the target time. "
            f"The cooking time can be set in the format MMSS (minutes and seconds), where MM and SS are two-digit numbers."
        )
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
