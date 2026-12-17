import re


# Read the news article from the text file
with open("news_article.txt", "r", encoding="utf-8") as file:
    article = file.read()


# Count how many times a specific word appears
def count_specific_word(text, word):
    if word == "":
        return 0

    words = re.findall(r"\b" + re.escape(word) + r"\b", text, re.IGNORECASE)
    return len(words)


# Find the most common word in the article
def identify_most_common_word(text):
    words = re.findall(r"\b[a-zA-Z]+\b", text.lower())

    if len(words) == 0:
        return None

    word_count = {}

    for word in words:
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1

    most_common = max(word_count, key=word_count.get)

    return most_common


# Calculate the average length of words
def calculate_average_word_length(text):
    words = re.findall(r"\b[a-zA-Z]+\b", text)

    if len(words) == 0:
        return 0

    total_length = 0

    for word in words:
        total_length += len(word)

    average = total_length / len(words)

    return float(average)


# Count the number of paragraphs
def count_paragraphs(text):
    if text.strip() == "":
        return 1

    paragraphs = re.split(r"\n\s*\n", text.strip())

    return len(paragraphs)


# Count the number of sentences
def count_sentences(text):
    if text.strip() == "":
        return 1

    sentences = re.findall(r"[.!?]", text)

    return len(sentences)


# Display the results
def main():
    print("\nNEWS ARTICLE ANALYSIS")
    print("---------------------")

    print("Most common word:", identify_most_common_word(article))
    print("Average word length:", calculate_average_word_length(article))
    print("Number of paragraphs:", count_paragraphs(article))
    print("Number of sentences:", count_sentences(article))

    # Ask the user which word they want to search for
    while True:
        search_word = input("\nEnter a word to count (or type 'exit' to quit): ")

        if search_word.lower() == "exit":
            print("Thank you for using the article analyzer!")
            break
        else:
            result = count_specific_word(article, search_word)
            print("The word", search_word, "appears", result, "times.")


if __name__ == "__main__":
    main()
