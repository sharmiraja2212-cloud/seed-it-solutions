"""
Problem: Q0.209 - Check Happy Number
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2027-01-01
Language: python
"""

import sys, json, math, collections, itertools, heapq, bisect, functools
from functools import reduce
from typing import *

import sys
def main():
    # Write your solution here
    n = int(input ())
    found = False 
    for i in range(n+1):
      if i * (i + 1) == n:
        found = True 
        break 
    if found:
      print("YES")
    else:
      print("NO")
  

if __name__ == '__main__':
    main()
