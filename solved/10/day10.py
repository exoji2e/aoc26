#!/usr/bin/python3
import sys, datetime
sys.path.extend(['..', '.'])
from collections import *
from runner import main, get_commands, fetch_input
from utils import *
from grid import Grid, Pos
import heapq

def get_day(): return 10
def get_year(): return 2026

def parse(ln):
    return lazy_ints(multi_split(ln, ' '))

def findCost1(chunk):
    G = Grid(chunk.split('\n'))
    ats = list(G.findAll('@'))
    Ss = list(G.findAll('S'))
    tot = 0
    for i, at in enumerate(ats):
        cost = G.bfs(at)
        w = None
        for s in Ss:
            if s in cost:
                w = cost[s]
        tot += w
    return tot

def solveGrid(chunk):
    G = Grid(chunk.split('\n'))
    ats = list(G.findAll('@'))
    Ss = list(G.findAll('S'))
    target = []
    for i, at in enumerate(ats):
        cost = G.bfs(at)
        for s in Ss:
            if s in cost:
                target.append((s.r, s.c))

    target = tuple(target)
    def dist(p, q):
        return abs(p[0] - q[0]) + abs(p[1] - q[1])
    def heuristic(u):
        ans = 0
        for i in range(len(u)):
            ans = max(ans, dist(u[i], target[i]))
        return ans
    pq = []
    seen = set()
    def hash(u):
        res = 0
        for r, c in u:
            res *= (G.W*G.R)
            res += r*G.W + c
        return res
            
    def add(u, cost):
        h = hash(u)
        if h in seen: return
        seen.add(h)
        heapq.heappush(pq, (cost + heuristic(u), cost, u))
    add(tuple(ats), 0)
    while pq:
        _, cost, u = heapq.heappop(pq)
        for dr, dc in grid4n(0, 0):
            l = []
            for r, c in u:
                nr, nc = r + dr, c + dc
                if G[nr][nc] != '#':
                    l.append((nr, nc))
                else:
                    l.append((r, c))
            v = tuple(l)
            if v == target:
                print('> cost', cost + 1)
                return cost + 1
            add(v, cost + 1)

    assert 0

def p1(v):
    chunks = v.split('\n\n')
    v = 1
    for i, chunk in enumerate(chunks):
        v *= findCost1(chunk)
    return v

def p2(v):
    chunks = v.split('\n\n')
    v = 1
    for i, chunk in enumerate(chunks):
        v *= solveGrid(chunk)
    return v

if __name__ == '__main__':
    options = get_commands()
    print('Commands:', options)
    main(get_year(), get_day(), p1, p2, options, FILE=__file__)
    # input_data = fetch_input(get_year(), get_day())
