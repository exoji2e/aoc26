#!/usr/bin/python3
import sys, datetime
sys.path.extend(['..', '.'])
from collections import *
from runner import main, get_commands, fetch_input
from utils import *
from grid import Grid, Pos
import heapq

def get_day(): return 8
def get_year(): return 2026



def find_prev_pos(orig, pos, err=False):
    L = len(orig)
    pR = [0, 0]
    prev = pR
    while pos >= L:
        L += pR[1] - pR[0] + 1
        prev = tuple(pR)
        pR[0] += 1
        pR[1] += 2
    if err:
        print(len(orig), pos, L, prev)
    d = L - pos - 1
    return prev[0] + d

def find_char_at(orig, pos):
    while pos >= len(orig):
        pos = find_prev_pos(orig, pos)
    return orig[pos]

def parse(lines):
    seed = lines[0].split()[-1]
    start = int(lines[1].split()[-1])
    L = int(lines[2].split()[-1])
    return seed, start, L

def p1(v):
    lns = get_lines(v)
    S, start, L = parse(lns)
    orig = S
    i = 0
    while len(S) <= start + L:
        S = S + S[i:2*i+1][::-1]
        i += 1
    return S[start-1:start-1+L]

def p2(v):
    lns = get_lines(v)
    S, start, L = parse(lns)
    add = 100000000000000
    pw = ''
    for i in range(L):
        pw += find_char_at(S, add + start + i - 1)
    return pw

if __name__ == '__main__':
    options = get_commands()
    print('Commands:', options)
    main(get_year(), get_day(), p1, p2, options, FILE=__file__)
    # input_data = fetch_input(get_year(), get_day())
