import re
from pathlib import Path
from collections import Counter
import socket

# Converts the contractions to words (the contras that appear in the read file)
contractions_dict = {
    "\'t": 'not',
    '\'s': 'is',
    '\'m': 'am',
    '\'ll': 'will'
}

# Ensures we are looking at the correct path when running the docker container
file_path_parent = Path(__file__).parent

# A dataclass to store basic information
class FileStats:
    def __init__(self, filepath: Path):
        self.filepath = filepath
        self.word_count: int = 0
        self.most_frequent_words: int = 0

# Counts the words in a given .txt file
def word_count(filename: Path) -> int:
    with open(filename, 'r', encoding='utf-8') as fp:
        text =  fp.read().lower()
        words = 0
        pos = False
        for letter in text:
            if letter.isalnum():
                pos = True
            if letter in [' ', '—', '\n'] and pos:
                words += 1
                pos = False
        return words

# Determines the 3 most frequent words in a file
def frequent_words_IF(filepath: Path) -> list:
    with open(filepath, 'r', encoding='utf-8') as fp:
        text = fp.read().lower()
        words = re.findall(r'\w+', text)
        most_common = Counter(words).most_common(3)
        return most_common

# Breaks contractions then determines the 3 most frequent words in a file
def frequent_words_cont(filepath: Path) -> list:
    with open(filepath, 'r', encoding='utf-8') as fp:
        text = fp.read().lower()
        for cont, val in contractions_dict.items():
            text = text.replace(cont, ' ' + val)
        text.replace('\'', ' \'')
        words = re.findall(r'\w+', text)
        most_common = Counter(words).most_common(3)
        return most_common

# Get the containers IP
def get_container_IP():
    hostname = socket.gethostname()
    return socket.gethostbyname(hostname)

def main():
    IF_file = FileStats(Path(Path(__file__).parent / '/data/IF.txt'))
    AlwaysRememberUsThisWay = FileStats(Path(Path(__file__).parent / '/data/AlwaysRememberUsThisWay.txt'))

    IF_file.word_count = word_count(IF_file.filepath)
    IF_file.most_frequent_words = frequent_words_IF(IF_file.filepath)

    AlwaysRememberUsThisWay.word_count = word_count(AlwaysRememberUsThisWay.filepath)
    AlwaysRememberUsThisWay.most_frequent_words = frequent_words_cont(AlwaysRememberUsThisWay.filepath)

    total_words: int = IF_file.word_count + AlwaysRememberUsThisWay.word_count # TODO
    host: str = get_container_IP()

    # Start writing to results.txt
    with open('results.txt', 'w') as f:
        f.write(f'IF.txt word count: {IF_file.word_count}\n')
        f.write(f'IF.txt frequent words: {IF_file.most_frequent_words}\n')
        f.write('\n')
        f.write(f'AlwaysRememberUsThisWay.txt word count: {AlwaysRememberUsThisWay.word_count}\n')
        f.write(f'AlwaysRememberUsThisWay.txt frequent words: {AlwaysRememberUsThisWay.most_frequent_words}\n')
        f.write('\n')
        f.write(f'Total word count: {total_words}')
        f.write('\n')
        f.write(f'Container IP: {host}')
    
    # Prints the results to the terminal
    with open('results.txt', 'r') as fp:
        text = fp.read()
        print(text)
    
main()
        