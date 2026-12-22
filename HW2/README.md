В `HW2/README.md` укажите:
1. Использованные `k`, `n_iterations`, `n_restarts` и `seed`.
2. Лучший найденный набор мотивов и его Score.
3. Все 30 значений Score в одной строке или компактной таблице.
4. Краткие ответы на вопросы:
- чем вероятностный выбор в Gibbs sampler отличается от Profile-most probable k-mer;
- почему при построении профиля удаляется текущий мотив выбранной последовательности;

# Homework 2
ФИО: Мамина Мария Александровна
Группа: 402

## Использованные значения
`k = 5, n_iterations = 200, n_restarts = 30, seed = 42`
`dna = ["CGCCCCTCTCGGGGGTGTTCAGTAAACGGCCA", "GGGCGAGGTATGTGTAAGTGCCAAGGTGCCAG", "TAGTACCGAGACCGAAAGAAGTATACAGGCGT", "TAGATCAAGTTTCAGGTGCACGTCGGTGAACC", "AATCCACCAGCTCCACGTGCAATGTTGGCCTA"]`

## Лучший найденный набор мотивов
GGGGT
GGCGA
AGACC
GGTGC
CGTGC

## Ряд Score
0.048828125 0.08984375 0.10546875 0.0400390625 0.1875 0.07421875 0.0546875 0.0361328125 0.109375 0.048828125 0.28125 0.1142578125 0.17578125 0.08203125 0.0966796875 0.0244140625 
0.02734375 0.029296875 0.087890625 0.046875 0.0478515625 0.0625 0.03515625 0.111328125 0.076171875 0.134765625 0.0419921875 0.34375 0.0439453125 0.07421875

## Краткие ответы на вопросы
1. Т.к. sampler работает множество раз (и на разных подстроках), понижается вероятность выбрать неподходящий паттерн.
2. Otherwise, if the chosen string turns out to be an outlier, it would impact the profile more and "drag down" the selection of the replacement.
