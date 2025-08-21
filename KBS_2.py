from collections import deque
from utils import shortlex

class KnuthBendixAlgorithm2:
    def __init__(self):
        self.S = []
        self.active = []
        self.leq = shortlex
        self.stack = deque()

    def REWRITE_FROM_LEFT(self, u):
        v = ''
        w = u
        while w != '':
            v = v + w[0]
            w = w[1:]
            for a, (p, q) in zip(self.active, self.S):
                if a and v.endswith(p):
                    w = q + w
                    v = v.removesuffix(p)
        return v

    def TEST(self):
        while len(self.stack) != 0:
            u, v = self.stack.pop()
            a = self.REWRITE_FROM_LEFT(u)
            b = self.REWRITE_FROM_LEFT(v)
            if a != b:
                if self.leq(a, b):
                     b, a = a, b
                self.S.append([a, b])
                self.active.append(True)
                for i in range(0, len(self.S)):
                    p_i, q_i = self.S[i]
                    if self.active[i]:
                        if a != p_i and a in p_i:
                            self.active[i] = False
                            self.stack.append((p_i, q_i))
                        elif a in q_i:
                            c = self.REWRITE_FROM_LEFT(q_i)
                            self.S[i][1] = c

    def OVERLAP(self, i, j):
        u_1, v_1 = self.S[i]
        u_2, v_2 = self.S[j]
        m = min(len(u_1), len(u_2)) - 1
        k = 1
        while k <= m and self.active[i] and self.active[j]:
            r = u_1[:(len(u_1) - k)]
            s = u_1[(len(u_1)-k):]
            if u_2.startswith(s):
                t = u_2.removeprefix(s)
                self.stack.append((r + v_2, v_1 + t))
                self.TEST()
            k = k + 1

    def KBS(self, R, leq):
        self.S = []
        self.active = []
        self.leq = leq
        self.stack = deque()

        for rule in R:
            self.stack.append(rule)
            self.TEST()

        i = 0
        counter = 0
        while i < len(self.S):
            j = 0
            while j <= i and self.active[i]:
                if self.active[j]:
                    counter += 1
                    self.OVERLAP(i, j)
                    if j < i and self.active[i] and self.active[j]:
                        self.OVERLAP(j, i)
                j = j + 1
            i = i + 1

        system = [(l, r) for [l, r], a in zip(self.S, self.active) if a is True]
        print(len(self.S))
        return system
