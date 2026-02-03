def remove_last_vowel(word):
    vowels = "aeiou"
    for i in range(len(word) - 1, -1, -1):  # loop backwards
        if word[i] in vowels:
            return word[:i] + word[i+1:]
    return word  # no vowel found
