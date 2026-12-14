def hamming_distance(first, second):
	d = 0
	if len(first) != len(second):
		exit()
	for i in range(len(first)):
		if first[i] != second[i]:
			d += 1
	return d
def reverse_complement(input_str):
	main_string = list(input_str)
	complement = ""
	for i in main_string:
		if i == "G":
			complement += "T"
		elif i == "T":
			complement += "G"
		elif i == "A":
			complement += "C"
		elif i == "C":
			complement += "A"
	return complement

def frequent_words_with_mismatches_and_reverse_complements(text, k, d):
	counters = {}
	for i in range(len(text)-k+1):
		word = text[i:(i+k)]
		counters[word] = 0
	words = counters.keys()
	for i in words:
		for j in words:
			if hamming_distance(i, j) <= d:
				counters[i] += 1
				counters[j] += 1
			elif hamming_distance(i, reverse_complement(j)) <= d:
				counters[i] += 1
				counters[j] += 1
	res = []
	m = max(counters.values())
	for i in counters.keys():
		if counters[i] == m:
			res.append(i)
	return(res)

print(frequent_words_with_mismatches_and_reverse_complements(text, k, d))
		