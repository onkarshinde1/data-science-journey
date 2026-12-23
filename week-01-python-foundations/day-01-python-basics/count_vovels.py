count = 0

s = "this is my india all indian are my brother and sisters."

def count_vovels(s):
    return sum(1 for ch in s.lower() if ch in "aeiou")


print (count_vovels(s))