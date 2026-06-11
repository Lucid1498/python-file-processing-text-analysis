# word frequency analysis

# import relevant libraries
import os
import string
from collections import Counter
import matplotlib.pyplot as plt

# Listing all the common English stop words
STOP_WORDS = {
    'the', 'and', 'is', 'to', 'in', 'it', 'you', 'that', 'of', 'for', 'on', 'with', 
    'as', 'was', 'at', 'by', 'an', 'be', 'this', 'have', 'from', 'or', 'but', 'not'
}

# Function to read all text files in a directory and combine their content
def read_files(directory):
    """Read all .txt files from the directory and return combined text."""
    combined_text = ""
    print(f"Looking for files in: {directory}")
    try:
        files = os.listdir(directory)
        print("Found files:", files)
        for file_name in files:
            if file_name.endswith('.txt'):
                file_path = os.path.join(directory, file_name)
                with open(file_path, 'r') as file:
                    combined_text += file.read() + " "
    except FileNotFoundError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
    return combined_text

def clean_and_count_words(text):
    """Clean text and count word frequencies."""
    # Normalize case and remove punctuation
    text = text.lower().translate(str.maketrans("", "", string.punctuation))
    
    # Split into words and remove stop words
    words = [word for word in text.split() if word not in STOP_WORDS]
    
    # Counting word frequencies
    return Counter(words)
    # Plot the top 10 word frequency graph
def plot_word_frequencies(word_freq):
    """Plot the top 10 word frequencies."""
    top_words = word_freq.most_common(10)
    words, counts = zip(*top_words)
    
    plt.figure(figsize=(10, 6))
    plt.bar(words, counts, color='skyblue')
    plt.title("Top 10 Word Frequencies")
    plt.xlabel("Words")
    plt.ylabel("Counts")
    plt.show()

    # Implementation on Poem.txt files in the directory
if __name__ == "__main__":
    directory = directory = os.path.join(os.path.dirname(__file__), "data")  # Current directory
    combined_text = read_files(directory)
    word_frequencies = clean_and_count_words(combined_text)
    
    print("Top 10 Words:")
    for word, count in word_frequencies.most_common(10):
        print(f"{word}: {count}")
    
    plot_word_frequencies(word_frequencies)
