from collections import Counter,defaultdict
from itertools import permutations,combinations
words=["apple","banana","apple","cherry","banana","apple"]
print("Counter:",Counter(words))
dd=defaultdict(list)
for w in words: dd[w[0]].append(w)
print("By letter:",dict(dd))
print("Perms AB r=2:",list(permutations('AB',2)))
print("Combos 123 r=2:",list(combinations([1,2,3],2)))
