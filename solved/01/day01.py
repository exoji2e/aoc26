#!/usr/bin/python3
import sys, datetime
sys.path.extend(['..', '.'])
from collections import *
from runner import main, get_commands
from utils import *
from grid import Grid, Pos
import heapq

def get_day(): return 1
def get_year(): return 2026

def parse(ln):
    return lazy_ints(multi_split(ln, ' '))

def p1(v):
    lns = get_lines(v)
    C = Counter()
    for ln in lns:
        C[int(ln)] += 1
    items = sorted(C.items(), key=lambda x: x[1])
    vs = [k for k, _ in items[-3:]]
    return vs[0]*vs[1]*vs[2]

def p2(v):
    lns = get_lines(v)
    C = Counter()
    for ln in lns:
        C[int(ln)] += 1
    items = sorted(C.items(), key=lambda x: x[1])
    vs = [k for k, _ in items[:3]]
    return vs[0]*vs[1]*vs[2]

LAST_INPUT = None
def save_input(v):
    global LAST_INPUT
    LAST_INPUT = v

if __name__ == '__main__':
    options = get_commands()
    print('Commands:', options)
    main(get_year(), get_day(), p1, p2, options, FILE=__file__)
