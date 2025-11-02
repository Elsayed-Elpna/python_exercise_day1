text = input("Enter text: ")

total_chars_with_spaces = len(text)
print("Total characters (with spaces):", total_chars_with_spaces)

text_no_spaces = text.replace(" ", "")
total_chars_without_spaces = len(text_no_spaces)
print("Total characters (without spaces):", total_chars_without_spaces)

words = text.split()
total_words = len(words)
print("Total words:", total_words)

text_lower = text.lower()
char_freq = {}
for ch in text_lower:
  if ch != " ":
    if ch in char_freq:
      char_freq[ch] += 1
    else:
      char_freq[ch] = 1 

max_count = max(char_freq.values())

is_palindrome = text_no_spaces.lower() == text_no_spaces.lower()[::-1]
reversed_text = text[::-1]

print("Character frequency:", char_freq)

print("Is palindrome:", "Yes" if is_palindrome else "No")
print("Reversed:", reversed_text)
