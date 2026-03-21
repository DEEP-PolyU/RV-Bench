import random

class Question():

    def initialization(self):
        self.nums = [random.randint(1, 10) for _ in range(4)]
        self.nums.sort(reverse=True)

    def solution(self):
        nums = self.nums
        if nums[0] < nums[1] + nums[2]:
            return sum(nums)
        else:
            return 0

    def generation(self):
        question = (f"Given the side lengths {self.nums[0]}, {self.nums[1]}, and {self.nums[2]}, what is the largest "
                    f"perimeter of a valid triangle that can be formed?")
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}
