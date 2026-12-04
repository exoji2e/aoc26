#!/usr/bin/python3
import sys, datetime
sys.path.extend(['..', '.'])
from collections import *
from runner import main, get_commands, fetch_input
from utils import *
from grid import Grid, Pos
import heapq

def get_day(): return 4
def get_year(): return 2026

def parse(ln):
    return lazy_ints(multi_split(ln, ' '))

def solve(ln):
    for i in range(1, len(ln) + 1):
        ok = True
        C = {}
        for j, ch in enumerate(ln):
            if ch == '?': continue
            k = j % i
            if k not in C:
                C[k] = ch
            else:
                if ch != C[k]:
                    ok = False
                    break
        if ok: return i


def p1(v):
    lns = get_lines(v)
    ans = 0
    for ln in lns:
        ans += solve(ln)
    return ans

def p2(v):
    ln = v.replace('\n', '')
    return solve(ln)

if __name__ == '__main__':
    options = get_commands()
    print('Commands:', options)
    main(get_year(), get_day(), p1, p2, options, FILE=__file__)
    # input_data = fetch_input(get_year(), get_day())
