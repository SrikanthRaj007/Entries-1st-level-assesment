def palindrome(str):
    if str == str[::-1]: #checks the code with its reverse
        return True
    else:
        return False
str = input()
palindrome(str)
