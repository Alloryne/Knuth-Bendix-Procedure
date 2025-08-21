from rewrite import REWRITE_FROM_LEFT
from utils import LONGEST_COMMON_PREFIX, shortlex



class KnuthBendixAlgorithm1:
	def __init__(self):
		self.S = []
		self.leq = shortlex

	def TEST(self, u, v):
		l = REWRITE_FROM_LEFT(u, self.S)
		r = REWRITE_FROM_LEFT(v, self.S)
		if l != r:
			if self.leq(l, r):
				r, l = l, r
			print("APPENDING")
			print(u, v)
			print(l, r)
			self.S.append((l, r))


	def OVERLAP(self, i, j):
		p_i, q_i = self.S[i]
		p_j, q_j = self.S[j]
		for k in range(1, len(p_i) + 1):
			a = p_i[:(len(p_i)-k)]
			b = p_i[(len(p_i)-k):]
			u = LONGEST_COMMON_PREFIX([b, p_j])
			d = b.removeprefix(u)
			e = p_j.removeprefix(u)
			if d == '' or e == '':
				print('OVERLAP')
				print(i, j, k)
				print(u)
				self.TEST(a + q_j + d, q_i + e)

	# Get set of left sides from rules from S that have every proper
	# subword reduced according to S.
	def IRREDUCIBLE_SET(self):
		P_set = []
		for (p, _) in self.S:
			p_prefix = p[:-1]
			p_suffix = p[1:]
			p_prefix_rewritten = REWRITE_FROM_LEFT(p_prefix, self.S)
			p_suffix_rewritten = REWRITE_FROM_LEFT(p_suffix, self.S)
			if p_prefix == p_prefix_rewritten and p_suffix == p_suffix_rewritten:
				P_set.append(p)
		return P_set

	def KBS(self, R, leq):
		system = []
		self.S = []
		self.leq = leq

		for (p, q) in R:
			self.TEST(p, q)

		print(self.S)

		i = 0
		while i < len(self.S):
			for j in range(0, i+1):
				self.OVERLAP(i, j)
				if j < i:
					self.OVERLAP(j, i)
			i += 1

		print(self.S)

		P_set = self.IRREDUCIBLE_SET()
		for p in P_set:
			q = REWRITE_FROM_LEFT(p, self.S)
			system.append((p, q))
		return system