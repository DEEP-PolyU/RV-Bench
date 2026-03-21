'''
{
        "problem": "Find the value of $a_2+a_4+a_6+a_8+\\dots+a_{98}$ if $a_1, a_2, a_3, \\ldots$ is an arithmetic progression with common difference $1$ and \\[a_1+a_2+a_3+\\dots+a_{98}=137.\\]",
        "solution": "Let $S = a_1 + a_3 + \\dots + a_{97}$ and $T = a_2 + a_4 + \\dots + a_{98}$. Then the given equation states that $S + T = 137$, and we want to find $T$.\n\nWe can build another equation relating $S$ and $T$: note that \\[\\begin{aligned} T-S &= (a_2-a_1) + (a_4-a_3) + \\dots + (a_{98}-a_{97}) \\\\ &= \\underbrace{1 + 1 + \\dots + 1}_{49 \\text{ times }} \\\\ &= 49 \\end{aligned}\\]since $(a_n)$ has common difference $1$. Then, adding the two equations $S+T=137$ and $T-S=49$, we get $2T=137+49=186$, so $T = \\tfrac{186}{2} = \\boxed{93}$.",
        "idx": 479
    }
'''

import random

class Question:
    def initialization(self):
        while True:
            self.N = random.choice(range(10, 51, 2))  # Even number between 10 and 50
            self.d = random.randint(1, 5)  # Common difference between 1 and 5
            T_candidate_range = range(10, 200)  # Reasonable range for T
            self.T = random.choice(T_candidate_range)
            S_total = (4 * self.T - self.N * self.d) / 2
            if S_total > 0 and S_total.is_integer() and S_total < 500:
                self.S_total = int(S_total)
                break

    def solution(self):
        N = self.N
        d = self.d
        S_total = self.S_total
        N_over_2 = N // 2
        N_d_half = N_over_2 * d
        two_T = S_total + N_d_half
        T = two_T // 2  # This should match self.T

        return T

    def generation(self):
        question = (
            f"Find the value of $a_2+a_4+a_6+\\dots+a_{{{self.N}}}$ if "
            f"$ a_1, a_2, a_3, \\ldots $ is an arithmetic progression with common difference "
            f"${self.d}$ and \\[a_1+a_2+a_3+\\dots+a_{{{self.N}}}={self.S_total}.\\]"
        )
        answer = f"{self.T}"
        return {"Question": question, "Answer": answer}
    
# 创建对象并生成问题
object = Question()
object.initialization()
print(object.generation())