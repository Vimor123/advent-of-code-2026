input_file = open("input.txt")

barcodes = []

for line in input_file:
    barcodes.append(line.strip())

input_file.close()

def substring_length_fits(barcode, substring_length):
    current_substring_list = ["?"] * substring_length
    for i in range(len(barcode) // substring_length):
        current_text = barcode[i * substring_length:(i + 1) * substring_length]
        for j, character in enumerate(current_text):
            if character != "?":
                if current_substring_list[j] == "?":
                    current_substring_list[j] = character
                elif current_substring_list[j] != character:
                    return False

    remaining_text = barcode[len(barcode) // substring_length * substring_length:]
    for i, character in enumerate(remaining_text):
        if character != "?":
            if current_substring_list[i] == "?":
                current_substring_list[i] = character
            elif current_substring_list[i] != character:
                return False

    return True


s = 0
for barcode in barcodes:
    for i in range(1, len(barcode) + 1):
        if substring_length_fits(barcode, i):
            s += i
            break

print(s)
