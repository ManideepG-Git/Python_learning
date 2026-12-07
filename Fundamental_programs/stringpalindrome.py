
text = input("enter the word to check whether it is palindrome string or not : ").lower()


if text == text[::-1]:
    print("This text is palindrome string")
else:
    print("This text is not a palindrome string")