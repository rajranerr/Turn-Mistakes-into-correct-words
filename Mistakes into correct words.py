# Import TextBlob
from textblob import TextBlob

# Prompt the user for input
input_text = input("Please enter some misspelled texts: ")

# Convert the input string to a list of words using split()
words = input_text.split()

# Correct the spelling of each word
corrected_words = [TextBlob(word).correct() for word in words]

# Display the results
print("Original Words:", words)
print("Corrected Words:", ' '.join(str(word) for word in corrected_words))