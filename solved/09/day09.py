#!/usr/bin/python3
import sys, datetime
sys.path.extend(['..', '.'])
from collections import *
from runner import main, get_commands, fetch_input
from utils import *
from grid import Grid, Pos
import heapq

sys.setrecursionlimit(10**4)

def get_day(): return 9
def get_year(): return 2026

def parse(ln):
    return lazy_ints(multi_split(ln, ' '))

OK = {
    'F': {(0, 1), (1, 0)},
    'L': {(0, 1), (-1, 0)},
    'J': {(0, -1), (-1, 0)},
    '7': {(0, -1), (1, 0)},
    '|': {(1, 0), (-1, 0)},
    '-': {(0, 1), (0, -1)}
}

class Solver:
    def __init__(self, G):
        self.G = G
        self.tot = countAllValid(G)
        self.dots = findAllDots(G)
        self.rec_cnt = 0
        self.max_depth = 0

    def find_next_dot(self, at):
        while at < len(self.dots):
            r, c = self.dots[at]
            if self.G[r][c] == '.':
                return at
            at += 1
        return -1

    def solve(self):
        assert self._solve(0, 0), "couldn't find solution"
        return self.G

    def _solve(self, at, depth):
        self.rec_cnt += 1
        self.max_depth = max(self.max_depth, depth)
        at = self.find_next_dot(at)
        if at == -1:
            return True
        r, c = self.dots[at]
        valid = validPlaceMents(self.G, r, c)
        if not valid:
            return False
        for v in valid:
            self.G[r][c] = v
            ok, changes = deduceGrid2(self.G, r, c, self.tot)
            if ok:
                if self._solve(at, depth+1):
                    return True
            undo(self.G, changes)
        return False

def countAllValid(G):
    cnt = 0
    for line in G:
        for ch in line:
            if ch != '#':
                cnt += 1
    return cnt

def findAllDots(G):
    dots = []
    for r in range(len(G)):
        for c in range(len(G[0])):
            if G[r][c] == '.':
                dots.append((r, c))
    return dots

def isOpen(ch, dx, dy):
    if ch == '.': return 1
    if ch == '#': return 0
    for ok_dx, ok_dy in OK[ch]:
        if (ok_dx == dx and ok_dy == dy):
            return 2
    return False

def validPlaceMents(G, r, c):
    OPEN = set()
    FORCED = set()
    for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
        chr = G[r+dr][c+dc]
        open_type = isOpen(chr, -dr, -dc)
        if open_type == 1:
            OPEN.add((dr, dc))
        if open_type == 2:
            OPEN.add((dr, dc))
            FORCED.add((dr, dc))
    valid = []
    for key, L in OK.items():
        if len(L & OPEN) == 2 and len(L & FORCED) == len(FORCED):
            valid.append(key)
    return valid

def hasSmallLoop(G, changes, tot):
    V = set()
    for r, c in changes:
        if G[r][c] not in OK: continue
        if (r, c) in V: continue
        q = [(r, c)]
        V.add(q[0])
        foundDot = False
        for r, c in q:
            if G[r][c] == '.': 
                continue
            for dr, dc in OK[G[r][c]]:
                T = nr, nc = r +dr, c+dc
                if G[nr][nc] == '.':
                    foundDot = True
                if T not in V:
                    q.append(T)
                    V.add(T)
        if not foundDot:
            if len(q) == tot:
                return False
            return True
    return False
                
def undo(G, changed):
    for r, c in changed:
        G[r][c] = '.'

def deduceGrid2(G, r, c, tot):
    q = [(r, c)]
    changed = [(r, c)]
    for r, c in q:
        for nc, nr in grid4n(r, c):
            if G[nr][nc] != '.': continue
            valid = validPlaceMents(G, nr, nc)
            if len(valid) == 0:
                return 0, changed
            if len(valid) == 1:
                changed.append((nr, nc))
                G[nr][nc] = valid[0]
                q.append((nr, nc))
    if hasSmallLoop(G, changed, tot):
        return 0, changed
    return 1, changed

def deduceGrid(G):
    ch = True
    i = 0
    changes = []
    while ch:
        i+= 1
        ch = False
        dots = 0
        for r in range(1, len(G)-1):
            for c in range(1, len(G[0]) - 1):
                if G[r][c] != '.': continue
                dots += 1
                valid = validPlaceMents(G, r, c)
                if len(valid) == 1:
                    ch = True
                    G[r][c] = valid[0]
                    changes.append((r, c))

def padGrid(G):
    R, C = len(G), len(G[0])
    G2 = [['#' for _ in range(C+2)] for _ in range(R+2)]
    for r in range(R):
        for c in range(C):
            G2[r+1][c+1] = G[r][c]
    return G2

COST = {
    '|': 2,
    '-': 3 ,
    'F': 5 ,
    '7': 7 ,
    'L': 11,
    'J': 13,
}

def getCost(G):
    ans = 0
    for r in range(len(G)-2):
        for c in range(len(G[0])-2):
            ch = G[r+1][c+1]
            if ch not in COST: continue
            ans += COST[ch] * (1 + r + c*1000)
    return ans

def p1(v):
    G = padGrid(get_lines(v))
    deduceGrid(G)
    return getCost(G)
    

def p2(v):
    G = padGrid(get_lines(v))
    deduceGrid(G)
    solver = Solver(G)
    G = solver.solve()
    # print('\n'.join(''.join(line) for line in G))
    return getCost(G)

if __name__ == '__main__':
    options = get_commands()
    print('Commands:', options)
    main(get_year(), get_day(), p1, p2, options, FILE=__file__)
    # input_data = fetch_input(get_year(), get_day())
