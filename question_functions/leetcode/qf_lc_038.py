import random

class Question():
    def initialization(self):
        self.s = ''.join(random.choice('01') for _ in range(random.randint(3, 6)))

    def solution(self):
        ones, n, m = self.s.count('1'), len(self.s), 10 ** 9 + 7
        if ones == 0:
            return (n - 2) * (n - 1) // 2 % m
        if ones % 3 != 0:
            return 0
        ones_in_each_splited_block = ones // 3
        count = ways_of_first_cut = ways_of_second_cut = 0
        for char in self.s:
            if char == '1':
                count += 1
            if count == ones_in_each_splited_block:
                ways_of_first_cut += 1
            elif count == 2 * ones_in_each_splited_block:
                ways_of_second_cut += 1
        return ways_of_first_cut * ways_of_second_cut % m  

    def generation(self):
        question = f"Given a binary string s = \"{self.s}\", you can split s into 3 non-empty strings s1, s2, and s3 where s1 + s2 + s3 = s. Answer the number of ways s can be split such that the number of ones is the same in s1, s2, and s3. Since the answer may be too large, answer it modulo 10^9 + 7."
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
