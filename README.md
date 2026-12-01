# Word Frequency Counter
**Author:** Robert Klumph

## Description:
The Word Frequency Counter is a Python program that goes through text files and identifies the ten most frequently used words. 
The Word Frequency Counter reads the file, then removes any punctuation, converts all the text in the file to lowercase, and then counts how many times each word is present in the file. 

## Features:
 - Reads text files provided by the user
 - Converts all text to lowercase
 - Removes punctuation
 - Counts the frequency of each word
 - Displays the ten most frequently occurring words
 - Displays the total number of words and the number of unique words
 - Handles common file-reading errors, such as missing files and permissions errors

## Project Structure:
 - main.py: Runs the program and handles any user inputs
 - analyzer.py: Has the WordFrequencyAnalyzer class that contains the text-processing functionality of the program
 - sample.txt: A sample text file for testing the program

## Requirements:
 - Python 3

## How to Run:
 1. Open a terminal in the project directory
 2. Run the program using python main.py
 3. At the prompt, enter the name or path of the text file you want to analyze

## Output:
 The program displays a table containing the ten most frequently used words and what those frequencies are.
 The program also displays the total number of words and the total number of unique words found in the file. 
 
