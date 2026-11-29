
class WordFrequencyAnalyzer:

    def __init__(self):
        self.text = ""
        self.word_counts = {}

    def read_file(self, filename):
        try:
            with open(filename, "r", encoding="utf-8") as file:
                self.text = file.read()
                return True

        except FileNotFoundError:
            print(f"Error: The file '{filename}' was not found.")
            return False

        except PermissionError:
            print(f"Error: Permission denied when accessing '{filename}'.")
            return False

        except OSError as error:
            print(f"Error: Could not read the file. {error}")
            return False

    def clean_text(self):
        self.text = self.text.lower()

        punctuation = ".,!?;:\"'()[]{}"

        for character in punctuation:
            self.text = self.text.replace(character, "")

    def count_words(self):
        self.word_counts = {}
        
        words = self.text.split()

        for word in words:
            if word in self.word_counts:
                self.word_counts[word] += 1
            else:
                self.word_counts[word] = 1

    def get_top_words(self):
        sorted_words = sorted(
            self.word_counts.items(),
            key=lambda item: item[1],
            reverse=True
        )

        return sorted_words[:10]

    def display_results(self):
        top_words = self.get_top_words()

        print("\n================================")
        print("       WORD FREQUENCY COUNTER")
        print("================================")

        print("\nTop 10 Most Frequent Words\n")
        print(f"{'Word':<20} {'Frequency':>10}")
        print("-" * 32)

        for word, frequency in top_words:
            print(f"{word:<20} {frequency:>10}")

        total_words = sum(self.word_counts.values())
        unique_words = len(self.word_counts)

        print("\n" + "-" * 32)
        print(f"Total words: {total_words}")
        print(f"Unique words: {unique_words}")
