import re
from multiprocessing import Pool
from collections import defaultdict

WORD_RE = re.compile(r"[\w']+")

# Read file
def read_file(filename):
    with open(filename, 'r', encoding='utf-8') as file:
        return file.readlines()

# Mapper Function
def mapper(line):
    pairs = []
    
    for word in WORD_RE.findall(line):
        word = word.lower()
        pairs.append((word, 1))
        
    return pairs

# Reducer Function
def reducer(mapped_data):
    word_count = defaultdict(int)

    for sublist in mapped_data:
        for word, count in sublist:
            word_count[word] += count

    return word_count

# Main Function
def main(filename, target_word):
    lines = read_file(filename)

    # Parallel Mapping
    with Pool() as pool:
        mapped_data = pool.map(mapper, lines)

    # Reducing
    reduced_data = reducer(mapped_data)

    # Frequency of target word
    frequency = reduced_data.get(target_word.lower(), 0)

    print(f"\nThe frequency of '{target_word}' is: {frequency}")

# Driver Code
if __name__ == "__main__":
    filename = input("Enter file name: ")
    target_word = input("Enter target word: ")

    main(filename, target_word)