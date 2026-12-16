def reverse_complement(input_str):
	main_string = list(input_str)
	complement = ""
	for i in main_string:
		if i == "G":
			complement += "C"
		elif i == "T":
			complement += "A"
		elif i == "A":
			complement += "T"
		elif i == "C":
			complement += "G"
	complement = complement[::-1]
	return complement
text = "AAAACCCGGT"
print(reverse_complement(text))