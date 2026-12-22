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
	weights = []
	for word in windows:
		weight = 0
		weight = pr(word, profile)	
		weights.append(weight)
	window = random.choices(windows, weights, k=1)
	return str(window[0])

def pr(pattern, profile):
	p = 1
	for i in range(len(pattern)):
		p = p*profile[pos(pattern[i])][i]
	return p
#def score(motifs):
	
#	return score_res

def gibbs_sampler(dna, k, N, rng = random.random()):
	motifs = []
	l = len(dna[0])
	t = len(dna)
	for word in dna:
		r = random.randint(0, l-k)
		motifs.append(word[r:(r+k)])
	print(motifs)
	#motifs = random_motifs(dna, k, rng)
	best_motifs = motifs
	for j in range(N):
		i = random.randint(0, t-1)
		profile = [[0.0 for p in range(k)] for q in range(4)]
		for position in range(k):
			counters = [1 for q in range(4)]
			for h in range(t):
				if h != i:
					counters[pos(motifs[h][position])] += 1
			su = sum(counters)
			for q in range(4):
				profile[q][position] = counters[q]/su
		motifs[i] = str(profile_randomly_generated_kmer(dna[i], k, profile))
		score_existing = 0
		score_candidate = 0
		for y in motifs:
			score_candidate += pr(y, profile) # Здесь метрика совсем неправильная
		for y in best_motifs:
			score_existing += pr(y, profile)
		if score_candidate > score_existing:
		#if score_candidate < score_existing:
			best_motifs = motifs
	return best_motifs, score_existing
def repeated_gibbs_sampler(dna, k, n_iterations, n_restarts, seed):
	random.seed(seed)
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

text = "CGCCCCTCTCGGGGGTGTTCAGTAAACGGCCA"
profile = [0.2, 0.2, 0.3, 0.2, 0.3], [0.4, 0.3, 0.1, 0.5, 0.1], [0.3, 0.3, 0.5, 0.2, 0.4], [0.1, 0.2, 0.1, 0.1, 0.2]
#ACGT
dna = ["CGCCCCTCTCGGGGGTGTTCAGTAAACGGCCA", "GGGCGAGGTATGTGTAAGTGCCAAGGTGCCAG", "TAGTACCGAGACCGAAAGAAGTATACAGGCGT", "TAGATCAAGTTTCAGGTGCACGTCGGTGAACC", "AATCCACCAGCTCCACGTGCAATGTTGGCCTA"]
a, b = repeated_gibbs_sampler(dna, 5, 200, 30, 42)
#print(profile_randomly_generated_kmer(text, 5, profile, rng = random.random()))
for i in a:
	print(i)
print(*b)

