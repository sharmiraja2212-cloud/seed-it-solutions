"""
Problem: Q0.179 - Frequency of Each Digit in a Number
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
    n = input ()
    for i in range (10):
      count = n.count(str(i))
      print(i, ":",count)
      
    pass

if __name__ == '__main__':
    main()
