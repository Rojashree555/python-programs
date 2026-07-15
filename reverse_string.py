def reverse_string(s):
    return s[::-1]

input="Hello_World"
reverse_string=reverse_string(input)
print(input)
print(reverse_string)

def reverse_string(s):
    reversed_string = ""
    for char in s:
        reversed_string = char + reversed_string
    return reversed_string

input="HI ROJASHREE"
reverse_string=reverse_string(input)
print(input)
print(reverse_string)