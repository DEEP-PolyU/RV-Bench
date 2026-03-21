import json
import os
import re
from os import environ

from datasets import Dataset, DatasetDict

from opencompass.openicl import BaseEvaluator
from opencompass.registry import LOAD_DATASET, TEXT_POSTPROCESSORS
from opencompass.utils import get_data_path

from .base import BaseDataset


@LOAD_DATASET.register_module()
class LeetCodeRVDataset(BaseDataset):
    @staticmethod
    def load(path: str, name: str):
        path = get_data_path(path)
        data = []
        with open(os.path.join(path, name), 'r', encoding='utf-8') as f:
            for line in f:
                line = json.loads(line.strip())
                data.append(line)
        dataset = Dataset.from_list(data)
        return dataset


class LeetCodeRVEvaluator(BaseEvaluator):
    def oe(self):
        return
