# Returns u rewritten with rules from S
def REWRITE_FROM_LEFT(u, S):
    v = ''
    w = u
    while w != '':
        v = v + w[0]
        w = w[1:]
        for (p, q) in S:
            if v.endswith(p):
                w = q + w
                v = v.removesuffix(p)
    return v