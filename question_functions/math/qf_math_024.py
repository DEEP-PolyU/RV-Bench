""" 
A company makes a six-sided hollow aluminum container in the shape of a rectangular prism as shown. The container is $10^{''}$ by $10^{''}$ by $12^{''}$. Aluminum costs $\\$0.05$ per square inch. What is the cost, in dollars, of the aluminum used to make one container?\n\n[asy]\n\nimport three;\n\ndraw((0,0,0)--(1,0,0)--(1,1,0)--(0,1,0)--(0,0,0)--cycle,linewidth(1));\n\ndraw((1,0,0)--(1,0,-1)--(1,1,-1)--(1,1,0)--(1,0,0)--cycle,linewidth(1));\n\ndraw((0,1,0)--(1,1,0)--(1,1,-1)--(0,1,-1)--(0,1,0)--cycle,linewidth(1));\n\nlabel(\"$12^{''}$\",(1,0,-.5),W);\n\nlabel(\"$10^{''}$\",(.5,0,0),N);\n\nlabel(\"$10^{''}$\",(0,.5,0),N);\n\n[\/asy]

The amount of aluminum used is equal to the surface area of the container. The horizontal faces have area $10\\cdot10=100$ square inches. The vertical faces have area $12\\cdot10=120$ square inches. Thus, the total surface area is $2\\cdot100+4\\cdot120=680$ square inches. Since aluminum costs $\\$0.05$ per square inch, the total cost is $680\\cdot\\$0.05=\\boxed{34}$ dollars.
"""
import random

# S2 
class Question:
    def initialization(self):
        # 定义容器的尺寸
        self.length = random.randint(5, 15)  # 长度，单位：英寸
        self.width = random.randint(5, 15)   # 宽度，单位：英寸
        self.height = random.randint(5, 15)  # 高度，单位：英寸
        # 定义铝的成本 
        self.cost_per = round(random.uniform(0.1, 2), 2)   

    def solution(self):
        # 计算表面积
        surface_area = 2 * (self.length * self.width + self.width * self.height + self.height * self.length)

        # 计算总成本
        total_cost = surface_area * self.cost_per
        return total_cost

    def generation(self):
        # 生成问题描述
        question = "There is a six-sided hollow aluminum container in the shape of a rectangular prism. The container is $%d^{''}$ by $%d^{''}$ by $%d^{''}$. Aluminum costs $\\$%s$ per square inch. What is the cost of the aluminum used to make one container?" % (self.length, self.width, self.height, "{:.2f}".format(self.cost_per))
        answer = self.solution()
        return {"Question": question, "Answer": f"{answer:.2f}"}

object = Question()
object.initialization()
print(object.generation())

