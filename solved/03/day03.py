#!/usr/bin/python3
import sys, datetime
sys.path.extend(['..', '.'])
from collections import *
from runner import main, get_commands, fetch_input
from utils import *
from grid import Grid, Pos
import heapq

def get_day(): return 3
def get_year(): return 2026

def parse(ln):
    return lazy_ints(multi_split(ln, ' '))

def p1(v):
    lns = get_lines(v)
    G = Grid(lns)
    cnt = 0
    for r in range(G.R):
        for c in range(G.W):
            if G[Pos(r, c)] == '#':
                for k in range(1, min(G.R - r, G.W - c)):
                    cells = [Pos(r + k, c), Pos(r, c + k), Pos(r+k, c+k)]
                    if all(G[cell] == '#' for cell in cells):
                        cnt += 1
    return cnt


def p2(v):
    lns = get_lines(v)
    G = Grid(lns)
    cnt = 0
    for r in range(G.R):
        for c in range(G.W):
            if G[Pos(r, c)] == '#':
                for dr in range(0, G.R - r):
                    for dc in range(1, G.W - c):
                        dR, dC = dr, dc
                        cell = Pos(r, c)
                        for _ in range(3):
                            cell = cell + (dR, dC)
                            if not (G.inside(cell) and G[cell] == '#'):
                                break
                            dR, dC = dC, -dR
                        else:
                            cnt += 1
    return cnt

if __name__ == '__main__':
    options = get_commands()
    print('Commands:', options)
    main(get_year(), get_day(), p1, p2, options, FILE=__file__)
    # input_data = fetch_input(get_year(), get_day())
