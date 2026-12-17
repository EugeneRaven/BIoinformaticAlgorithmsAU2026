import random
def random_motifs(dna, k, rng = random.random()):
	windows = []
	for entry in dna:
		r = int(rng*len(dna))
		windows.append(entry[r:(r+k)])
	return windows
def pos(s):
	if s == "A":
		return 0
	elif s == "C":
		return 1
	elif s == "G":
		return 2
	elif s == "T":
		return 3
def profile_randomly_generated_kmer(text, k, profile, rng = random.random()):
	windows = []
	for i in range(len(text)-k+1):
		windows.append(text[i:(i+k)])
	weights = {}
	for word in windows:
		weight = 0
		for i in range(len(word)):
			weight += profile[pos(word[i])][i]
		weight = round(weight, 1)
		weights[word] = weight
	window = random.choices(list(weights.keys()), list(weights.values()), k=1)
	return str(window[0])

def pr(pattern, profile): # Насколько понимаю, речь о вероятности паттерна при данном профиле
	p = 1
	for i in range(len(pattern)):
		p = p*profile[pos(pattern[i])][i]
	return p
def gibbs_sampler(dna, k, N):
	motifs = []
	l = len(dna[0])
	t = len(dna)
	for word in dna:
		r = random.randint(0, l-k-1)
		motifs.append(word[r:(r+k)])
	best_motifs = motifs
	for j in range(N):
		i = random.randint(0, t-1)
		profile = [[0.0 for p in range(k)] for q in range(4)]
		for position in range(k):
			counters = [0 for q in range(4)]
			for h in range(t):
				if h != i:
					counters[pos(motifs[h][position])] += 1
			su = sum(counters)
			for q in range(4):
				profile[q][position] = round(counters[q]/su, 2)
		motifs[i] = str(profile_randomly_generated_kmer(dna[i], k, profile))
		score_existing = 0
		score_candidate = 0
		for y in motifs:
			score_candidate += pr(y, profile)
		for y in best_motifs:
			score_existing += pr(y, profile)
		if score_candidate > score_existing:
			best_motifs = motifs
	return best_motifs, score_existing
def repeated_gibbs_sampler(dna, k, n_iterations, n_restarts, seed):
	rng = random.Random(seed)
	all_scores = []
	best_score = 0
	chosen_motifs = []
	for y in range(n_restarts):
		best_motifs, score = gibbs_sampler(dna, k, n_iterations)
		if score > best_score:
			best_score = score
			chosen_motifs = best_motifs
		all_scores.append(score)
	return chosen_motifs, all_scores

#text = "CGCCCCTCTCGGGGGTGTTCAGTAAACGGCCA"
#profile = [0.2, 0.2, 0.3, 0.2, 0.3], [0.4, 0.3, 0.1, 0.5, 0.1], [0.3, 0.3, 0.5, 0.2, 0.4], [0.1, 0.2, 0.1, 0.1, 0.2]
#ACGT
dna = ["CGCCCCTCTCGGGGGTGTTCAGTAAACGGCCA", "GGGCGAGGTATGTGTAAGTGCCAAGGTGCCAG", "TAGTACCGAGACCGAAAGAAGTATACAGGCGT", "TAGATCAAGTTTCAGGTGCACGTCGGTGAACC", "AATCCACCAGCTCCACGTGCAATGTTGGCCTA"]
a, b = repeated_gibbs_sampler(dna, 5, 200, 30, 42)
print(a)
print(b)

