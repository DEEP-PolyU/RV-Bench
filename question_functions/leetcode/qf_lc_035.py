import random

class Question():
    def initialization(self):
        self.n = random.randint(1, 100)

    def solution(self):
        # The minimum number of operations needed to make all elements equal
        # is the sum of the differences between each element and the target value (n).
        # Since the array is [1, 3, 5, ..., (2 * (n-1) + 1)], the target value is n.
        # The sum of the differences can be calculated as the sum of the first n/2 odd numbers.
        if self.n % 2 == 0:
            return (self.n // 2) * (self.n // 2)
        else:
            return (self.n // 2) * (self.n // 2 + 1)

    def generation(self):
        question = f"You have an array arr of length n where arr[i] = (2 * i) + 1 for all valid values of i (i.e., 0 <= i < n). In one operation, you can select two indices x and y where 0 <= x, y < n and subtract 1 from arr[x] and add 1 to arr[y] (i.e., perform arr[x] -= 1 and arr[y] += 1). The goal is to make all the elements of the array equal. It is guaranteed that all the elements of the array can be made equal using some operations. Given an integer n = {self.n}, the length of the array, answer the minimum number of operations needed to make all the elements of arr equal."
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
