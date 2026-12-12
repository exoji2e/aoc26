#!/usr/bin/python3
import sys, datetime
sys.path.extend(['..', '.'])
from collections import *
from runner import main, get_commands, fetch_input
from utils import *
from grid import Grid, Pos
import heapq

def get_day(): return 11
def get_year(): return 2026

def parse(ln):
    return lazy_ints(multi_split(ln, ' '))

def p1(v):
    lns = get_lines(v)
    acc = 2026
    for ln in lns:
        if 'if' in ln:
            ln = ln + ' else acc'
        ln = ln.replace('acc = ', '')
        acc = eval(ln)
    return acc

def p2(v):
    q = [(2026, 2026)]
    lines = v.split('\n')[::-1]
    for i, line in enumerate(lines):
        q2 = []
        alwaysTrue, T, less, mod, neg = parse(line)
        if alwaysTrue:
            for lo, hi in q:
                loN = mod - lo if neg else lo - mod
                hiN = mod - hi if neg else hi - mod
                q2.append((min(loN, hiN), max(hiN, loN)))
            q = sorted(q2)
            continue
        for lo, hi in q:
            if not less:
                mx = min(T, hi)
                if lo <= mx:
                    q2.append((lo, mx))
            else:
                mn = max(lo, T)
                if mn <= hi:
                    q2.append((mn, hi))

            a = mod - lo if neg else lo - mod
            b = mod - hi if neg else hi - mod
            a, b = min(a, b), max(a, b)
            if less:
                if a < T:
                    q2.append((a, min(b, T-1)))
            else:
                if b > T:
                    q2.append((max(a, T+1), b))
        q = merge(q2)
    res = sum(hi - lo + 1 for lo, hi in q)
    return res

def parse(line):
    alwaysTrue = False
    less = False
    v = 0
    if 'if' not in line:
        expr = lambda x: True
        alwaysTrue = True
    else:
        line, expr = line.split('if')
        arr = expr.split()
        v = int(arr[2])
        less = arr[1] == '<'
    arr = line.split()
    if arr[3] == '-':
        v2 = int(arr[2])
        neg = True
    else:
        v2 = int(arr[4])
        neg = False
    return alwaysTrue, v, less, v2, neg

def merge(q):
    res = []
    q = sorted(q)
    last = q[0]
    for item in q[1:]:
        if last[1] + 1 >= item[0]:
            last = last[0], max(last[1], item[1])
        else:
            res.append(last)
            last = item
    res.append(last)
    return res



if __name__ == '__main__':
    options = get_commands()
    print('Commands:', options)
    main(get_year(), get_day(), p1, p2, options, FILE=__file__)
    # input_data = fetch_input(get_year(), get_day())
