def hamming_distance(first, second):
	d = 0
	if len(first) != len(second):
		exit()
	for i in range(len(first)):
		if first[i] != second[i]:
			d += 1
	return d
first = str(input("Sequence: "))
second = str(input("Sequence: "))
print(hamming_distance(first, second))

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
			for i in range(l-1):
				temp += replace_letter(word, i)
		res += temp
		d -= 1
	res = list(dict.fromkeys(res))
	return res
