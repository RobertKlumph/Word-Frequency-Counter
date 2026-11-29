
from analyzer import WordFrequencyAnalyzer
from pathlib import Path

analyzer = WordFrequencyAnalyzer()

filename = input("Enter the name or path of the text file: ")

if not Path(filename).is_absolute():
    filename = Path(__file__).parent / filename

if analyzer.read_file(filename):
    analyzer.clean_text()
    analyzer.count_words()
    analyzer.display_results()
