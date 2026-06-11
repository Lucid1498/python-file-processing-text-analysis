# longest word

# This script finds the longest word(s) in a text file.
def find_longest_words(file_name):
    try:
        # Opening the file and reading content
        with open(file_name, 'r') as file:
            words = file.read().split()

        # Cleaning up words by removing punctuation
        cleaned_words = [''.join(char for char in word if char.isalnum()) for word in words]

        # Determine the maximum length of words
        max_length = max(len(word) for word in cleaned_words)

        # Collecting all words with the maximum length
        longest_words = [word for word in cleaned_words if len(word) == max_length]

        return longest_words

    except FileNotFoundError:
        print(f"Error: The file '{file_name}' was not found.")
        return []
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return []

# Implementation on Test.txt
if __name__ == "__main__":
    file_name = "data/test.txt"
    longest_words = find_longest_words( file_name)
    print(longest_words)
