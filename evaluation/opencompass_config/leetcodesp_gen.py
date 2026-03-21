from opencompass.openicl.icl_prompt_template import PromptTemplate
from opencompass.openicl.icl_retriever import ZeroRetriever
from opencompass.openicl.icl_inferencer import GenInferencer
from opencompass.datasets import LeetCodeSpDataset, LeetCodeSpEvaluator

system_prompt = ("You're a math expert. Provide your solution and output your final answer in the formats:"
                 " $\\boxed{ANSWER}$ and 'Final Answer: The final answer is $ANSWER$', replacing ANSWER with your result.")

leetcodesp_reader_cfg = dict(input_columns=['question'], output_column='answer')

leetcodesp_infer_cfg = dict(
    prompt_template=dict(
        type=PromptTemplate,
        template=dict(round=[
            dict(role='SYSTEM', prompt=system_prompt),
            dict(role='HUMAN', prompt='Problem:\nYou are climbing a staircase. It takes 3 steps to reach the top. Each '
                                      'time you can either climb 1 or 2 steps. In how many distinct ways can you climb '
                                      'to the top?\nSolution:'),
            dict(role='BOT', prompt='There are 5 ways to climb to the top. 1. 1 step + 1 step + 1 step + 1 step, 2. 1 '
                                    'step + 1 step + 2 steps, 3. 1 step + 2 steps + 1 step, 4. 2 steps + 1 step + 1 '
                                    'step, 5. 2 steps + 2 steps. Therefore, there is $\\boxed{5}$ way to climb to the '
                                    'top.\nFinal Answer: The final answer is $5$. I hope it is correct.\n'),
            dict(role='HUMAN', prompt='Problem:\nYou are playing the following Nim Game with your friend: Initially, '
                                      'there is a heap of stones on the table. You and your friend will alternate taking '
                                      'turns, and you go first. On each turn, the person whose turn it is will remove 1 '
                                      'to 3 stones from the heap. The one who removes the last stone is the winner. '
                                      'Given 4 stones in the heap, answer True if you can win the game assuming both you '
                                      'and your friend play optimally, otherwise answer False.\nSolution:'),
            dict(role='BOT', prompt='These are the possible outcomes: 1. I remove 1 stone. My friend removes 3 stones, '
                                    'including the last stone. My friend wins. 2. I remove 2 stones. My friend removes '
                                    '2 stones, including the last stone. My friend wins. 3. I remove 3 stones. My friend '
                                    'removes the last stone. My friend wins. In all outcomes, my friend wins. It will be '
                                    '$\\boxed{False}$ that I can win the game.\nFinal Answer: The final answer is $False$. '
                                    'I hope it is correct.\n'),
            dict(role='HUMAN', prompt='Problem:\nThere is a forest with an unknown number of rabbits. We asked n rabbits '
                                      '"How many rabbits have the same color as you?" and collected the answers in an '
                                      'integer array answers where answers[i] is the answer of the ith rabbit. Given the '
                                      'array answers = [1,1,2], answer the minimum number of rabbits that could be in the '
                                      'forest.\nSolution:'),
            dict(role='BOT', prompt='The two rabbits that answered "1" could both be the same color, say red. The rabbit '
                                    'that answered "2" can\'t be red or the answers would be inconsistent. Say the rabbit '
                                    'that answered "2" was blue. Then there should be 2 other blue rabbits in the forest '
                                    'that didn\'t answer into the array. The smallest possible number of rabbits in the '
                                    'forest is therefore 5: 3 that answered plus 2 that didn\'t. So the minimum number '
                                    'of rabbits that could be $\\boxed{5}$ in the forest.\nFinal Answer: The final answer '
                                    'is $5$. I hope it is correct.\n'),
            dict(role='HUMAN', prompt='Problem:\nYou are given an integer array nums = [1,3,6] and an integer k = 3. For '
                                      'each index i where 0 <= i < nums.length, change nums[i] to be either nums[i] + k '
                                      'or nums[i] - k. The score of nums is the difference between the maximum and minimum '
                                      'elements in nums. Answer the minimum score of nums after changing the values at '
                                      'each index.\nSolution:'),
            dict(role='BOT', prompt='Change nums to be [4, 6, 3]. The score is max(nums) - min(nums) = 6 - 3 = '
                                    '$\\boxed{3}$.\nFinal Answer: The final answer is $3$. I hope it is correct.\n'),
            dict(role='HUMAN', prompt='Problem:\n{question}\nSolution:\n'),
        ])),
    retriever=dict(type=ZeroRetriever),
    inferencer=dict(type=GenInferencer, max_out_len=2048))

leetcodesp_eval_cfg = dict(
    evaluator=dict(type=LeetCodeSpEvaluator))

leetcodesp_datasets = [
    dict(
        type=LeetCodeSpDataset,
        abbr='leetcodesp',
        path='data/leetcodesp',
        name='leetcodesp.jsonl',
        reader_cfg=leetcodesp_reader_cfg,
        infer_cfg=leetcodesp_infer_cfg,
        eval_cfg=leetcodesp_eval_cfg)
]
