from utils import arbitrary_shortlex_ordering
from KBS_1 import KnuthBendixAlgorithm1
from KBS_2 import KnuthBendixAlgorithm2

def MONOID_1():
    X = ['a', 'A', 'b', 'B']
    leq = arbitrary_shortlex_ordering(X)
    R = [('aA', ''), ('Aa', ''), ('bB', ''), ('Bb', ''), ('ba', 'ab')]
    kbs = KnuthBendixAlgorithm2()
    system = kbs.KBS(R, leq)
    expected = [('aA', ''), ('Aa', ''), ('bB', ''), ('Bb', ''),
                ('ba', 'ab'), ('bA', 'Ab'), ('Ba', 'aB'), ('BA', 'AB')]
    print(system)
    assert(set(system) == set(expected))

def DIHEDRAL_3():
    X = ['x', 'X', 'y', 'Y']
    leq = arbitrary_shortlex_ordering(X)
    R = [('xX', ''), ('Xx', ''), ('yY', ''), ('Yy', ''),
         ('xx', 'X'), ('y', 'Y'), ('yX', 'xy') ]
    kbs = KnuthBendixAlgorithm2()
    system = kbs.KBS(R, leq)
    expected = [('xX', ''), ('Xx', ''), ('xx', 'X'), ('Y', 'y'),
                ('yX', 'xy'), ('XX', 'x'), ('yy', ''), ('yx', 'Xy')]
    print(system)
    assert(set(system) == set(expected))

def Small():
    X = ['a', 'b', 'B']
    leq = arbitrary_shortlex_ordering(X)
    R = [('aa', ''), ('bB', ''), ('bbb', ''),
         ('ab' * 7, ''), ('abaB' * 4, '')]
    kbs = KnuthBendixAlgorithm2()
    system = kbs.KBS(R, leq)
    print(system)

def Large():
    X = ['a', 'b', 'B']
    leq = arbitrary_shortlex_ordering(X)
    R = [('aa', ''), ('bB', ''), ('bbb', ''),
         ('ab' * 7, ''), ('abaB' * 8, '')]
    kbs = KnuthBendixAlgorithm2()
    system = kbs.KBS(R, leq)
    print(system)

if __name__ == '__main__':
    Small()
    pass