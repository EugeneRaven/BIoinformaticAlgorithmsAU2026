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
profile = [0.2, 0.2, 0.3, 0.2, 0.3], [0.4, 0.3, 0.1, 0.5, 0.1], [0.3, 0.3, 0.5, 0.2, 0.4], [0.1, 0.2, 0.1, 0.1, 0.2]
#ACGT
dna = ["CGCCCCTCTCGGGGGTGTTCAGTAAACGGCCA", "GGGCGAGGTATGTGTAAGTGCCAAGGTGCCAG", "TAGTACCGAGACCGAAAGAAGTATACAGGCGT", "TAGATCAAGTTTCAGGTGCACGTCGGTGAACC", "AATCCACCAGCTCCACGTGCAATGTTGGCCTA"]

