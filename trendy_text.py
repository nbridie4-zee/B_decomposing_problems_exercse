
def remove_last_vowel(word):
    vowels = "aeiou"
    
    for i in range(len(word) - 1, -1, -1):
        if word[i] in vowels:
            return word[:i] + word[i+1:]
    return word  

def trendy_text(sentence):
    words = sentence.split()
    new_words = [remove_last_vowel(word) for word in words]
    return " ".join(new_words)
