# Python File Processing and Text Analysis

## Overview

This repository contains Python programs that demonstrate file handling, exception handling, text processing, and basic text analytics. The exercises focus on reading and writing files, processing text data, analyzing word frequencies, and visualizing results using Python libraries.

## Programs Included

### 1. Longest Word Finder

- Reads a text file and identifies the longest word(s)
- Removes punctuation before processing
- Handles file-related errors gracefully

### 2. Number Processing and File Update

- Reads numeric values from a text file
- Performs division using the first two numbers
- Appends a new calculated value to the file
- Handles:
  - FileNotFoundError
  - ZeroDivisionError
  - Invalid input scenarios

### 3. Word Frequency Analysis

- Reads multiple text files from a directory
- Combines text from all files
- Normalizes text by converting to lowercase
- Removes punctuation
- Excludes common English stop words
- Calculates word frequencies using collections.Counter
- Displays the top occurring words
- Generates a bar chart visualization using Matplotlib

## Skills Demonstrated

- Python Programming
- File Handling
- Exception Handling
- Text Processing
- Data Cleaning
- Word Frequency Analysis
- Data Visualization
- Directory Traversal
- Problem Solving

## Technologies

- Python 3
- Matplotlib
- Collections (Counter)
- OS Module
- String Module

## Repository Structure

```text
python-file-processing-text-analysis/
│
├── longest_word.py
├── store_to_txt.py
├── word_frequency_analysis.py
│
├── data/
│   ├── test.txt
│   ├── numbers.txt
│   ├── poem1.txt
│   ├── poem2.txt
│   └── poem3.txt
│
├── README.md
└── .gitignore
```

## Learning Objectives

This project demonstrates practical applications of Python file processing and text analytics techniques. The exercises introduce concepts commonly used in data preprocessing, natural language processing, and automated file-based workflows.