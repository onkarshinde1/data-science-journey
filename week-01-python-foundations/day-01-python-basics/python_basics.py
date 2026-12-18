# Day 1 — Python revision practice
# Rule: write each function yourself first, then run and check.

def count_vowels(s):
    """Return number of vowels in a string."""
    return sum(1 for ch in s.lower() if ch in "aeiou")

def find_max(nums):
    """Return the largest number without using max()."""
    biggest = nums[0]
    for n in nums:
        if n > biggest:
            biggest = n
    return biggest

def word_frequency(text):
    """Return a dict of word -> count."""
    freq = {}
    for word in text.lower().split():
        freq[word] = freq.get(word, 0) + 1
    return freq

def is_prime(n):
    """Return True if n is prime."""
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def remove_duplicates(items):
    """Remove duplicates, keep original order."""
    seen = []
    for item in items:
        if item not in seen:
            seen.append(item)
    return seen

if __name__ == "__main__":
    print(count_vowels("data science"))          # 5
    print(find_max([3, 9, 2, 7]))                # 9
    print(word_frequency("ml ml data ml data"))  # {'ml': 3, 'data': 2}
    print([n for n in range(2, 20) if is_prime(n)])
    print(remove_duplicates([1, 2, 2, 3, 1]))    # [1, 2, 3]
