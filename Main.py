#Python program to change the cases of letters in a string
def changeTheCase(s):
    result = ""
    for i in s:
        #Changing lower case to upper case
        if i.islower():
            result = result + i.upper()
        #Upper case to lower case
        if i.isupper():
            result = result + i.lower()
    return result


#Driver code
inp = input("Enter string: ")
print("String after change lower case to upper case and vice versa-")
print(changeTheCase(inp))