import sys
from stats import get_num_words, get_num_strings, text_characteristics

def main():
    print(f"Usage: python3 main.py <path_to_book>")
    try:
        text_characteristics(sys.argv[1])
    except:
        exit(1)

main()
