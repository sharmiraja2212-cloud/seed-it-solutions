"""
Problem: Q0.233 - Count Elements Greater Than All Prior Elements
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-29
Language: python
"""

import sys, json, math, collections, itertools, heapq, bisect, functools
from functools import reduce
from typing import *

import sys
def main():
    # Write your solution here
    n = int(input())
    arr = list(map(int,input().split()))
    count = 0
    maximum = float('-inf')
    for i in range (n):
      if arr [i] > maximum:
        count+=1
        maximum = arr[i]
    print(count )
    pass

if __name__ == '__main__':
    main()
