from __future__ import annotations

import os
import pprint
import subprocess
import sys
from argparse import Namespace
from copy import deepcopy
from datetime import datetime
from multiprocessing import Pool

from loguru import logger
from tqdm import tqdm

from sentsplit import config
from sentsplit.segment import SentSplit
from sentsplit.train import train_crf_model
from sentsplit.utils import write_lines


def sentsplit_train(args: Namespace) -> None:
    pass


def call_sentsplit_batch(line: str) -> list[str]:
    pass


def sentsplit_segment(args: Namespace) -> None:
    pass
