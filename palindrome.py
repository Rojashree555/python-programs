word = "madam"
reverse_word=word[::-1]
if word == reverse_word:
    print("Palindrome")
else:
    print("Not Palindrome")

number = int(input("Enter a number: "))
text=str(number)

reverse_text=text[::-1]
if text == reverse_text:
    print("Palindrome")
else:
    print("Not Palindrome")