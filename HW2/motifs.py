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
text = "CGCCCCTCTCGGGGGTGTTCAGTAAACGGCCA"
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
		print(i)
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
		# Here you compare the scores, but I don't quite understand which score it's talking about.
		for y in motifs:
			print(y)
	return profile

#profile = [0.2, 0.2, 0.3, 0.2, 0.3], [0.4, 0.3, 0.1, 0.5, 0.1], [0.3, 0.3, 0.5, 0.2, 0.4], [0.1, 0.2, 0.1, 0.1, 0.2]
#ACGT
dna = ["CGCCCCTCTCGGGGGTGTTCAGTAAACGGCCA", "GGGCGAGGTATGTGTAAGTGCCAAGGTGCCAG", "TAGTACCGAGACCGAAAGAAGTATACAGGCGT", "TAGATCAAGTTTCAGGTGCACGTCGGTGAACC", "AATCCACCAGCTCCACGTGCAATGTTGGCCTA"]
test = gibbs_sampler(dna, 5, 6)

