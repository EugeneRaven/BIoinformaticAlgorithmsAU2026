def reverse_complement(input_str):
	main_string = list(input_str)
	complement = ""
	dict = {"A": "T", "T": "A", "G": "C", "C": "G"}
	for i in main_string:
		complement += dict[i]
	complement = complement[::-1]
	return complement
text = "AAAACCCGGT"
print(reverse_complement(text))