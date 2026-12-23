s = "this is my india not all indian are my brother and sisters."


count1 = len(s.split())
print(count1)  


count = 1
for ch in s:
    if ch == " ":
        count += 1

print(count)  # 4