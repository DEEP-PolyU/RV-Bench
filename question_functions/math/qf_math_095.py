
""" 
For a certain species of ocean fish, 8 fish can exist per cubic meter of water without the symptoms of overcrowding. If doctors want to study 600 fish, what is the minimum number of cubic meters of water necessary to maintain a healthy study environment?

We need 8 fish per cubic meter.  We have 600 fish, so we have $600\/8 = 75$ groups of 8 fish, which means we need $\\boxed{75}$ cubic meters of water.
"""
# S2
import math
import random
class Question():
    def initialization(self):
        # 随机生成每立方米水可以容纳的鱼的数量（范围在1到10之间）
        self.fish_per_cubic_meter = random.randint(1, 10)

        # 随机生成要研究的鱼的数量（范围在100到1000之间）
        self.total_fish = random.randint(100, 1000)

    def solution(self):
        # 计算所需的水的最小立方米数
        cubic_meters_needed = math.ceil(self.total_fish / self.fish_per_cubic_meter)
        return cubic_meters_needed

    def generation(self):
        question = f"For a certain species of ocean fish, {self.fish_per_cubic_meter} fish can exist per cubic meter of water without the symptoms of overcrowding. If doctors want to study {self.total_fish} fish, what is the minimum number of cubic meters of water necessary to maintain a healthy study environment?"
        answer = self.solution()
        return {"Question": question, "Answer": str(answer)}

object = Question()
object.initialization()
print(object.generation())