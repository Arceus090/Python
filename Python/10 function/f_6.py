def count_characters(*args):
    result = {}
    for word in args:
        for char in word:
            if char != " ":
                if char in result:
                    result[char] += 1
                else:
                    result[char] = 1
    return result


print(count_characters("Hello World", "Apple"))
