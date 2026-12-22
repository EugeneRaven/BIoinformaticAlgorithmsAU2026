def is_pair(a, b):
	c = {"A": "U", "U": "A", "G": "C", "C": "G"}
	if c[a] == b:
		return True
	else:
		return False

def secondary_structure(sequence):
	l = len(sequence)
	m = [[0]*l for i in range(l)] # Максимумы пар в подстроке [i:j]
	for sl in range(5, l+1): # Длина подстроки
		for i in range(l+1-sl):
			j = i+sl-1
			temp = max(m[i+1][j], m[i][j-1])
			temp2 = m[i+1][j-1]+1
			if is_pair(sequence[i], sequence[j]) and temp2 > temp:
				temp = temp2
			for k in range(i+1, j):
				temp2 = m[i][k] + m[k+1][j]
				if temp2 > temp:
					temp = temp2
			m[i][j] = temp
	pairs = []
	current_pair = [[0, l-1]]
	while current_pair:
		[i, j] = current_pair[-1]
		current_pair.pop()
		if j-i <= 3:
			continue
		if m[i][j] == m[i+1][j]:
			current_pair.append([i+1, j])
		elif m[i][j] == m[i][j-1]:
			current_pair.append([i, j-1])
		elif is_pair(sequence[i], sequence[j]) and m[i][j] == m[i+1][j-1]+1:
			current_pair.append([i+1, j-1])
			pairs.append([i+1, j-1])
		else:
			for k in range(i+1, j):
				if m[i][j] == m[i][k] + m[k+1][j]:
					current_pair += [[k+1,j],[i,k]]
					break
	
	temp = []
	for i in pairs:
		for j in i:
			temp.append(j)
	pairs_str = " ".join(str(i) for i in temp)
	return pairs_str

print(secondary_structure("GGACC"))
print(secondary_structure("AAACAUGAGGAUUACCCAUGU"))
print(secondary_structure("CGGGAUGAUGGAUCUUGAUGUGCCGAGACAUUG"))
