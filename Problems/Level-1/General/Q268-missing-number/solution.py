"""
Problem: Q268 - Missing Number
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2027-01-01
Language: python
"""

import sys, json, math, collections, itertools, heapq, bisect, functools, random
from collections import deque, defaultdict, Counter
from heapq import heappush, heappop, heapify
from bisect import bisect_left, bisect_right, insort
from math import inf, gcd, lcm, comb, perm, sqrt, ceil, floor, log2
from functools import reduce, lru_cache, cache
from typing import *

# ----------------------------------------------------------------------
# YOUR SOLUTION  <- Write your code inside the method below
# ----------------------------------------------------------------------
class Solution:
    def missingNumber(self, nums):
      n = len(nums)
      total = n * (n + 1) // 2
      return total - sum(nums)
      
        

# ----------------------------------------------------------------------
# DRIVER  (do not modify)
# ----------------------------------------------------------------------
if __name__ == '__main__':
    _raw = sys.stdin.read().strip()
    if _raw:
        _p = json.loads(_raw)
        _sol = Solution()
        if isinstance(_p, list) and len(_p) == 1 and isinstance(_p[0], (list, type(None))): _args = _p
        elif isinstance(_p, list) and not (len(_p) == 1 and isinstance(_p[0], list)): _args = [_p]
        else: _args = _p if isinstance(_p, list) else [_p]
        _cargs = [_args[0]]
        _res = _sol.missingNumber(*_cargs)
        _out = _res
        print(json.dumps(_out, separators=(',', ':')))
