"""
How many odd five-digit counting numbers can be formed by  choosing digits from the set $\\{1, 2, 3, 4, 5, 6, 7\\}$ if digits can be repeated?

We know a number is odd if and only if its unit digit is odd. so we have 4 choices for its units digit. Then we have 7 choices for each of the other digits, yielding $7\\times7\\times7\\times7\\times4=\\boxed{9604}$ numbers.
"""

# S3
import random
class Question():
    def initialization(self):
        self.digits_set = random.sample(range(1, 10), 7)
        self.original_problem = "How many odd five-digit counting numbers can be formed by  choosing digits from the set $\\{1, 2, 3, 4, 5, 6, 7\\}$ if digits can be repeated?"
    
    def solution(self):
        odd_digits = [digit for digit in self.digits_set if digit % 2 == 1]

        # 计算奇数五位数的总数
        choices_for_last_digit = len(odd_digits)  # 选择奇数的个数
        choices_for_other_digits = len(self.digits_set)  # 第一到第四位数字的选择个数

        # 计算总数
        total_odd_five_digit_numbers = (choices_for_other_digits ** 4) * choices_for_last_digit
        return total_odd_five_digit_numbers

    def generation(self):
        question = "How many odd five-digit counting numbers can be formed by choosing digits from the set $\\{%d, %d, %d, %d, %d, %d, %d\\}$ if digits can be repeated?" % (self.digits_set[0], self.digits_set[1], self.digits_set[2], self.digits_set[3], self.digits_set[4], self.digits_set[5], self.digits_set[6])
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}


object = Question()
object.initialization()
print(object.generation())