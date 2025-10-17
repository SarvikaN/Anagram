from itertools import permutations
def generate_anagrams(word):
    return set(''.join(p) for p in permutations(word))
def main():
    word = input("Enter a word: ")
    anagrams = generate_anagrams(word)
    if anagrams:
        print("\nAll possible anagrams are:")
        for anagram in anagrams:
            print(anagram)
    else:
        print("\nNo anagrams possible.")
if __name__ == "__main__":
    main()