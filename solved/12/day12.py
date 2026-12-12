#!/usr/bin/python3
import sys, datetime
sys.path.extend(['..', '.'])
from collections import *
from runner import main, get_commands, fetch_input
from utils import *
from grid import Grid, Pos
import heapq

def get_day(): return 12
def get_year(): return 2026

def parse(ln):
    return lazy_ints(multi_split(ln, ' '))

def toEges(map, key):
    L = len(map)
    mid = len(map)//2
    coords = [(0, mid), (mid, 0), (mid, L-1), (L-1, mid)]
    edges = []
    for S in coords:
        q = [S]
        V = {q[0]: 0}
        for r, c in q:
            for nr, nc in grid4n(r, c):
                if nr == L or nc == L: continue
                if nr == -1 or nc == -1: continue
                if map[nr][nc] == '#':
                    continue
                if (nr, nc) in V: continue
                T = nr, nc
                V[T] = V[r,c] + 1
                q.append(T)
        for T in coords:
            if S == T: continue
            if T in V:
                edges.append((S, T, V[T]))
    edges.append(((mid, L-1), (mid, L), 1))
    edges.append(((L-1, mid), (L, mid), 1))
    return edges

def recurse(rooms):
    rooms2 = {}
    for key, (rec, edges, L) in rooms.items():
        adj = defaultdict(dict)
        newL = L*len(rec)
        for r in range(len(rec)):
            for c in range(len(rec)):
                for s, t, w in rooms[rec[r][c]][1]:
                    dr = L*r
                    dc = L*c
                    sR = s[0] + dr, s[1] + dc
                    tR = t[0] + dr, t[1] + dc
                    adj[sR][tR] = w
                    adj[tR][sR] = w
        newEdges = []
        def isOnEdge(S):
            return min(S) == 0 or max(S) == newL
        for S in list(adj.keys()):
            if not isOnEdge(S): continue
            pq = []
            best = {}
            def add(u, c):
                if u not in best or best[u] > c:
                    best[u] = c
                    heapq.heappush(pq, (c, u))
            add(S, 0)
            while pq:
                c, u = heapq.heappop(pq)
                if best[u] != c: continue
                if isOnEdge(u) and u != S:
                    newEdges.append((S, u, c))
                for v, w in adj[u].items():
                    add(v, c + w)
        rooms2[key] = rec, newEdges, newL
        if key != 'T': continue
        bestCost = 10**18
        for s, t, w in newEdges:
            if s[1] == 0 and t[1] == newL:
                bestCost = min(bestCost, w)
    return rooms2, bestCost - 1   





                    



def p1(v):
    roomBlocks = v.split('\n\n\n')
    rooms = {}
    for roomBlock in roomBlocks:
        name, rec, map = roomBlock.split('\n\n')
        key = name.split()[1][1]
        rec = rec.split()
        map = map.split()
        edges = toEges(map, key)
        rooms[key] = rec, edges, len(map)
    for i in range(9):
        rooms, bestCost = recurse(rooms)
        # print(i, bestCost)
    return bestCost
    

def p2(v):
    return 'Deliver the supplies'

if __name__ == '__main__':
    options = get_commands()
    print('Commands:', options)
    main(get_year(), get_day(), p1, p2, options, FILE=__file__)
    # input_data = fetch_input(get_year(), get_day())
