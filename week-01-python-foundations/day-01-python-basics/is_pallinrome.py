s = "madammmm"

def is_pallinrome(s):
    if s == s[::-1]:
        print("str is pallinrome")
    else:
        print("str is not pallinrome")


is_pallinrome(s)