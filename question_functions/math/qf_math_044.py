""" 
Stacy has $d$ dollars. She enters a mall with $10$ shops and a lottery stall. First she goes to the lottery and her money is doubled, then she goes into the first shop and spends $1024$ dollars. After that she alternates playing the lottery and getting her money doubled (Stacy always wins) then going into a new shop and spending $\\$1024$. When she comes out of the last shop she has no money left. What is the minimum possible value of $d$?

After the first lottery and first shop, Stacy has\n\\[2d - 1024\\]dollars.  After the second lottery and second shop, Stacy has\n\\[2(2d - 1024) - 1024 = 2^2 d - (1 + 2) 1024\\]dollars.  After the third lottery and third shop, Stacy has\n\\[2(2^2 d - (1 + 2) 1024) - 1024 = 2^3 d - (1 + 2 + 2^2) 1024\\]dollars.\n\nMore generally, after the $n$th lottery and $n$th shop, Stacy has\n\\[2^n d - (1 + 2 + 2^2 + \\dots + 2^{n - 1}) 1024 = 2^n d - 1024 (2^n - 1)\\]dollars.  In particular, for $n = 10,$ Stacy has\n\\[1024d - 1024 (1023)\\]dollars, which is also 0.  Hence, $d = \\boxed{1023}.$
"""
import random
# S2
class Question:
    def initialization(self):
        while True:
            self.num_shops = random.randint(5, 15)
            self.spending_per_shop = random.choice([512, 1024, 2048, 4096])

            money_after_last_shop = 0  
            for i in range(self.num_shops, 0, -1):
                money_before_shop = money_after_last_shop + self.spending_per_shop
                money_before_lottery = money_before_shop / 2
                money_after_last_shop = money_before_lottery  
            
            if money_before_lottery % 1 == 0:
                self.answer = int(money_before_lottery)
                break

    def solution(self):
        return self.answer

    def generation(self):
        # 生成问题描述
        question = ("Someone has $d$ dollars. She enters a mall with $%d$ shops and a lottery stall. " % self.num_shops +
                   "First she goes to the lottery and her money is doubled, then she goes into the first shop and spends $%d$ dollars. " % self.spending_per_shop +
                   "After that she alternates playing the lottery and getting her money doubled then going into a new shop and spending $\\$%d$ dollars. " % self.spending_per_shop +
                   "When she comes out of the last shop she has no money left. What is the minimum possible value of $d$?")

        # 生成答案
        answer = self.solution()
        return {"Question": question, "Answer": f"{answer}"}


object = Question()
object.initialization()
print(object.generation())

