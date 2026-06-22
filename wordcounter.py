def count_words(filename):
    """Reads a file and returns the total number of words."""
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read()
            words = content.split()
            return len(words)
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
        return None
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return None

def main():
    print("--- Word Counter ---")
    filename = input("Enter the name or path of the text file: ")
    word_count = count_words(filename)
    
    if word_count is not None:
        print(f"The file '{filename}' contains {word_count} words.")

if __name__ == "__main__":
    main()
