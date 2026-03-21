import random

class Question():
    def initialization(self):
        self.s = ''.join(random.choice('01') for _ in range(random.randint(1, 10)))

    def solution(self):
        c = 0
        ans = 0
        for item in self.s:
            if item == '1':
                c += 1
            else:
                ans += c*(c+1)//2
                c = 0
        else:
            ans += c*(c+1)//2

    
        return ans % (10**9+7)

    def generation(self):
        question = f"Given a binary string s = \"{self.s}\", answer the number of substrings with all characters 1's. Since the answer may be too large, answer it modulo 10^9 + 7."
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
