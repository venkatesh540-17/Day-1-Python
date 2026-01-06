str = "heLLoomynNMEkOInnd"
result=""

for char in str:
    if 'a' <= char <= 'z':
        # Convert lowercase to uppercase
        result += char.upper()
    elif 'A' <= char <= 'Z':
        # Convert uppercase to lowercase
        result += char.lower()
    else:
        # Keep other characters (numbers, symbols, spaces) as is
        result += char
print(result)