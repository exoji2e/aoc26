#!/usr/bin/python3
import sys, datetime
sys.path.extend(['..', '.'])
from collections import *
from runner import main, get_commands, fetch_input
from utils import *
from grid import Grid, Pos
import heapq
import z3

def get_day(): return 7
def get_year(): return 2026

def parse(ln):
    arr = ln.split()
    item = arr[0]
    if arr[2] == 'at':
        cords = [int(c) for c in arr[3].split(',')]
        return (item, 0, cords)
    if arr[2] == 'between':
        return (item, 1, (arr[3], arr[5]))
    delta = [int(c) for c in arr[2].split(',')]
    F = arr[-1]
    return (item, 2, (F, delta))

def p1(v):
    lns = get_lines(v)
    chunks = v.split('\n\n')
    ans = 0
    known = {}
    relative = []
    for ln in lns:
        key, op, obj = parse(ln)
        if op == 0:
            known[key] = obj
        else:
            relative.append((key, (op, obj)))
    q = relative
    while "SHOVEL" not in known:
        q2 = []
        for key, (op, obj) in q:
            if op == 2:
                F, delta = obj
                if F in known:
                    at = delta[0] + known[F][0], delta[1] + known[F][1]
                    known[key] = at
                else:
                    q2.append((key, (op, obj)))
            elif op == 1:
                S, T = obj
                if S in known and T in known:
                    P, Q = known[S], known[T]
                    at = (P[0] + Q[0])//2, (P[1] + Q[1])//2
                    known[key] = at
                else:
                    q2.append((key, (op, obj)))
        q = q2

    x, y = known['SHOVEL']

    return f'{x},{y}'

def getVar(s, keyToVar):
    if s in keyToVar:
        return keyToVar[s]
    else:
        var = z3.Real(s)
        keyToVar[s] = var
        return var

def p2(v):
    lns = get_lines(v)
    s = z3.Solver()
    keyToVar = {}
    for ln in lns:
        key, op, obj = parse(ln)
        x_key = getVar(f'x_{key}', keyToVar)
        y_key = getVar(f'y_{key}', keyToVar)
        if op == 0:
            s.add(x_key == obj[0])
            s.add(y_key == obj[1])
        elif op == 1:
            x_a = getVar(f'x_{obj[0]}', keyToVar)
            y_a = getVar(f'y_{obj[0]}', keyToVar)
            x_b = getVar(f'x_{obj[1]}', keyToVar)
            y_b = getVar(f'y_{obj[1]}', keyToVar)
            s.add(2*x_key == x_a + x_b)
            s.add(2*y_key == y_a + y_b)
        else:
            F, (dx, dy) = obj
            x_a = getVar(f'x_{F}', keyToVar)
            y_a = getVar(f'y_{F}', keyToVar)
            s.add(x_key == x_a + dx)
            s.add(y_key == y_a + dy)
    vars = [getVar(f'x_X', keyToVar), getVar(f'y_X', keyToVar)]
    s.check()
    model = s.model()
    x, y = [model.evaluate(var) for var in vars]
    return f'{x},{y}'

if __name__ == '__main__':
    options = get_commands()
    print('Commands:', options)
    main(get_year(), get_day(), p1, p2, options, FILE=__file__)
    # input_data = fetch_input(get_year(), get_day())
