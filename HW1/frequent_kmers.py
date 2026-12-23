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
	dict = {"A": "T", "T": "A", "G": "C", "C": "G"}
	for i in main_string:
		complement += dict[i]
	complement = complement[::-1]
	return complement
def neighbors(pattern, d):
	def replace_letter(word, pos):
		new_strings = []
		for x in ['A', 'C', 'T', 'G']:
			new_strings.append(word[:pos]+x+word[(pos+1):])
		return new_strings
	l = len(pattern)
	if d > l-1:
		exit()
	res = [pattern]
	count = d
	while d > 0:
		for word in res:
			temp = []
			for i in range(l):
				temp += replace_letter(word, i)
		res += temp
		d -= 1
	res = list(dict.fromkeys(res))
	return res
def add_count(j, counters):
	if j not in counters.keys():
		counters[j] = 1
	else:
		counters[j] += 1
def frequent_words_with_mismatches_and_reverse_complements(text, k, d):
	counters = {}
	for i in range(len(text)-k+1):
		counters[(text[i:(i+k)])] = 0
	words = list(counters.keys())
	for i in words:
		for j in words:
			if hamming_distance(i, j) <= d:
				counters[i] += 1
				counters[j] += 1
			if hamming_distance(i, reverse_complement(j)) <= d:
				counters[i] += 1
				counters[j] += 1
		ne = neighbors(i, d)
		for j in ne:
			if j in words:
				counters[i] += 1
				add_count(j, counters)
			j1 = reverse_complement(j)
			if j1 in words:
				counters[i] += 1
				add_count(j1, counters)
	res = []
	m = max(counters.values())
	for i in counters.keys():
		if counters[i] == m:
			res.append(i)
	return(res)

#print(reverse_complement("AAAACCCGGT"))
print(*frequent_words_with_mismatches_and_reverse_complements("ACGTTGCATGTCGCATGATGCATGAGAGCT", 4, 1))

		