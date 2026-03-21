""" 
Alula has the following quiz scores: 17, 10, 9, 14, 16, 8 and 10. What must the sum of her next three quiz scores be in order to have an overall average of 14?

Alula has already taken 7 quizzes, so after taking three more quizzes she will have 10 scores.  For these scores to have an average of 14, they must have a sum of $14\\times10=140$.  The sum of 17, 10, 9, 14, 16, 8, and 10 is 84, so the three remaining scores must sum to $140-84=\\boxed{56}$.
"""
import random
import math 
# S3
class Question:
    def initialization(self):
        # Randomize the initial quiz scores and the target average
        self.num_quizzes = random.randint(3, 10)
        self.num_next_quizzes = random.randint(3, 7)
        self.scores = [random.randint(50, 100) for _ in range(self.num_quizzes)]
        self.target_average = random.randint(math.floor(sum(self.scores) / self.num_quizzes), max(self.scores)) 
        # 确保target 小于 required_next_three_sum
        while self.solution()>self.num_next_quizzes*100:
            self.target_average = random.randint(math.floor(sum(self.scores) / self.num_quizzes), max(self.scores)) 


    def solution(self):
        # Calculate the current sum of the scores
        current_sum = sum(self.scores)
        # Calculate the total number of quizzes after the next three
        total_quizzes = len(self.scores) + self.num_next_quizzes
        # Calculate the total sum required to achieve the target average
        required_total_sum = self.target_average * total_quizzes
        # Calculate the sum of the next three scores
        required_next_three_sum = required_total_sum - current_sum
        return required_next_three_sum

    def generation(self):
        # Generate the problem statement
        question = f"Someone has the following {self.num_quizzes} quiz scores: {', '.join(map(str, self.scores))}. " \
                   f"What must the sum of her next {self.num_next_quizzes} quiz scores be in order to have an overall average of {self.target_average}?"

        # Generate the answer
        answer = self.solution()
        return {"Question": question, "Answer": f"{answer}"}

object = Question()
object.initialization()
print(object.generation())
