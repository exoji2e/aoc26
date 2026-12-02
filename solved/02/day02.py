#!/usr/bin/python3
import sys, datetime
sys.path.extend(['..', '.'])
from collections import *
from runner import main, get_commands, fetch_input
from utils import *
from grid import Grid, Pos
import heapq

def get_day(): return 2
def get_year(): return 2026

def parse(ln):
    return lazy_ints(multi_split(ln, ' '))

def distance(line):
    pattern = 'roygbv'
    pos = 0
    ans = 0
    for ch in line:
        for i, x in enumerate(pattern):
            if x == ch:
                break
        delta = (i - pos)%len(pattern)
        if delta == 0: delta = len(pattern)
        ans += delta
        pos = i
    return ans


def p1(v):
    lns = get_lines(v)
    ln = lns[0]
    return distance(ln)

def p2(v):
    lns = get_lines(v)
    ln = lns[0]
    pattern = 'roygbv'
    mp = {v: -k for k, v in enumerate(pattern)}
    mp['r'] = -10
    ln = sorted(ln, key=lambda ch: mp[ch])
    return distance(ln)

if __name__ == '__main__':
    options = get_commands()
    print('Commands:', options)
    main(get_year(), get_day(), p1, p2, options, FILE=__file__)
    # input_data = fetch_input(get_year(), get_day())
