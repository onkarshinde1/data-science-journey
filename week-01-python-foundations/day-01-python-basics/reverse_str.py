s = "python"

def reverse_str(s):
    return s[::-1]


print(reverse_str(s))


s = "python"
reversed_str = ""

for i in range(len(s) - 1, -1, -1):
    reversed_str += s[i]

print(reversed_str)