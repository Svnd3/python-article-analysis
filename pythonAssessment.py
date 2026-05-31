import re
from collections import Counter


def count_specific_word(text, search_word):
    """
    Counts the number of times a specific word appears in the text.
    """
    words = re.findall(r"\b\w+\b", text.lower())
    count = 0

    for word in words:
        if word == search_word.lower():
            count += 1

    return count


def identify_most_common_word(text):
    """
    Returns the most common word in the text.
    """
    if text.strip() == "":
        return None

    words = re.findall(r"\b\w+\b", text.lower())

    if not words:
        return None

    word_counts = Counter(words)

    return word_counts.most_common(1)[0][0]


def calculate_average_word_length(text):
    """
    Calculates the average word length.
    """
    if text.strip() == "":
        return 0

    words = re.findall(r"\b\w+\b", text)

    if len(words) == 0:
        return 0

    total_length = 0

    for word in words:
        total_length += len(word)

    return total_length / len(words)


def count_paragraphs(text):
    """
    Counts paragraphs separated by blank lines.
    """
    if text.strip() == "":
        return 1

    paragraphs = [p for p in text.split("\n\n") if p.strip()]

    return len(paragraphs)


def count_sentences(text):
    """
    Counts sentences based on ., !, ?
    """
    if text.strip() == "":
        return 1

    sentences = re.split(r"[.!?]+", text)
    sentences = [s for s in sentences if s.strip()]

    return len(sentences)


# ---------------- MAIN PROGRAM ---------------- #

try:
    with open("news_article.txt", "r", encoding="utf-8") as file:
        article_text = file.read()

except FileNotFoundError:
    print("Error: news_article.txt was not found.")
    article_text = ""


running = True

while running:

    print("\n--- News Article Analysis ---")
    print("1. Count a specific word")
    print("2. Find most common word")
    print("3. Calculate average word length")
    print("4. Count paragraphs")
    print("5. Count sentences")
    print("6. Exit")

    choice = input("Choose an option (1-6): ")

    if choice == "1":
        search_word = input("Enter the word to search for: ")
        result = count_specific_word(article_text, search_word)
        print(f"'{search_word}' appears {result} time(s).")

    elif choice == "2":
        result = identify_most_common_word(article_text)
        print("Most common word:", result)

    elif choice == "3":
        result = calculate_average_word_length(article_text)
        print(f"Average word length: {result:.2f}")

    elif choice == "4":
        result = count_paragraphs(article_text)
        print("Number of paragraphs:", result)

    elif choice == "5":
        result = count_sentences(article_text)
        print("Number of sentences:", result)

    elif choice == "6":
        print("Program ended.")
        running = False

    else:
        print("Invalid choice. Please select a number from 1 to 6.")