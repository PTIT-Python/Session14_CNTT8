my_string = "Hello, I'm very happy when đi học Python"

lower_format_string = my_string.lower()

char_seq_dict = {}

for char in lower_format_string:
    if not char.isalnum():
        continue
    
    if char in char_seq_dict:
        char_seq_dict[char] += 1
    else:
        char_seq_dict[char] = 1

print(char_seq_dict)
