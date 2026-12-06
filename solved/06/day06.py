#!/usr/bin/python3
import sys, datetime
sys.path.extend(['..', '.'])
from collections import *
from runner import main, get_commands, fetch_input
from utils import *
from grid import Grid, Pos
import heapq

def get_day(): return 6
def get_year(): return 2026

def parse(ln):
    return lazy_ints(multi_split(ln, ' '))

def find(adj, cnt, connected, seen):
    for u, L in adj.items():
        if u not in seen and len(L) == cnt and len(L & connected) == len(connected):
            seen.add(u)
            return u

def flip(G):
    return [[G[j][i] for j in range(len(G))] for i in range(len(G))]

def rotate(G):
    L = len(G)
    G2 = [[-1]*len(G) for _ in range(len(G))]
    for i in range(len(G)):
        for j in range(len(G)):
            G2[i][j] = G[j][L-i-1]
    return G2
def find_2026(G, delta):
    for i in range(len(G)):
        for j in range(len(G)):
            if G[i][j] == '2026':
                return f'{i + delta[0]},{j + delta[1]}'

def test(G, spots):
    deltas = []
    for i in range(len(G)):
        for j in range(len(G)):
            v = G[i][j]
            if v in spots:
                ti, tj = spots[v] 
                deltas.append((ti - i, tj - j))
    if all(deltas[0] == d for d in deltas):
        return deltas[0]
    return False

# not 153

def extractG(lns):
    adj = defaultdict(set)
    for ln in lns:
        u, r = ln.split('-')
        for v in r.split(','):
            adj[u].add(v)
            adj[v].add(u)

    size = int(len(adj)**.5)
    G = [[-1]*size for _ in range(size)]
    S = min(adj, key=lambda v: len(adj[v]))
    G[0][0] = S
    seen = {G[0][0]}
    G[0][1] = find(adj, 3, {S}, seen)
    for i in range(size):
        for j in range(size):
            if G[i][j] != -1:
                continue
            neigh = filter_coords(grid4n(i, j), size, size)
            other = {G[ni][nj] for ni, nj in neigh if G[ni][nj] != -1}
            G[i][j] = find(adj, len(neigh), other, seen)
    return G


def p1(v):
    lns = get_lines(v)
    G = extractG(lns)
    size = len(G)
    return G[size//2][size//2]

def p2(v):
    lns = get_lines(v)
    G = extractG(lns)
    spots = {
        '1' : (47, 30),
        '2' : (29,59),
        '3' : (56,35)
        }
    for i in range(4):
        if delta := test(G, spots):
            return find_2026(G, delta)
        G = flip(G)
        if delta := test(G, spots):
            return find_2026(G, delta)
        G = flip(G)
        G = rotate(G)
    return p1(v)

if __name__ == '__main__':
    options = get_commands()
    print('Commands:', options)
    main(get_year(), get_day(), p1, p2, options, FILE=__file__)
    # input_data = fetch_input(get_year(), get_day())
