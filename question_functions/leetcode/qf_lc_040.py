import random

class Question():
    def initialization(self):
        self.n = random.randint(1, 6)

    def solution(self):
        # Initialize dp array
        dp = [[0] * 5 for _ in range(self.n + 1)]
        
        # Base case: length 1
        for j in range(5):
            dp[1][j] = 1
        
        # Fill dp array
        for i in range(2, self.n + 1):
            for j in range(5):
                dp[i][j] = sum(dp[i-1][k] for k in range(j + 1))
        
        # Sum up all the ways to form strings of length n
        result = sum(dp[self.n])
        return result

    def generation(self):
        question = f"Given an integer n = {self.n}, answer the number of strings of length n that consist only of vowels (a, e, i, o, u) and are lexicographically sorted. A string s is lexicographically sorted if for all valid i, s[i] is the same as or comes before s[i+1] in the alphabet."
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
