# method 1
string = "hello world"
reversed_string = string[::-1]
print(reversed_string)

# method 2
re = reversed(string)
reversed_string = "".join(re)
print(reversed_string)
