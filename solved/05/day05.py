#!/usr/bin/python3
import sys, datetime
sys.path.extend(['..', '.'])
from collections import *
from runner import main, get_commands, fetch_input
from utils import *
from grid import Grid, Pos
import heapq

def get_day(): return 5
def get_year(): return 2026

def parse(ln):
    return lazy_ints(multi_split(ln, ' '))

def apply_btn(curr, btn):
    if len(btn) == 1:
        return curr*10 + int(btn)
    if btn[0] == '*':
        v = int(btn[1])
        return curr*v
    if btn[0] == '/':
        return curr // int(btn[1]) 
    if btn == 'oct':
        return int(oct(curr)[2:])
    if btn == 'bksp':
        return curr // 10
    a, b = btn.split('->')
    return int(str(curr).replace(a, b))

def p1(v):
    lns = get_lines(v)
    ln = lns[0]
    btns = [s[1:-1] for s in ln.split()]
    found = set()
    q = [0]
    for _ in range(3):
        q2 = []
        for u in q:
            for b in btns:
                v = apply_btn(u, b)
                if v not in found:
                    found.add(v)
                    q2.append(v)
        q = q2
    return sum(found)

def p2(v):
    lns = get_lines(v)
    ln = lns[0]
    btns = [s[1:-1] for s in ln.split()]
    found = set()
    q = [0]
    while q:
        q2 = []
        for u in q:
            for b in btns:
                v = apply_btn(u, b)
                if v >= 10**4: continue
                if v not in found:
                    found.add(v)
                    q2.append(v)
        q = q2
    return sum(found)

if __name__ == '__main__':
    options = get_commands()
    print('Commands:', options)
    main(get_year(), get_day(), p1, p2, options, FILE=__file__)
    # input_data = fetch_input(get_year(), get_day())
