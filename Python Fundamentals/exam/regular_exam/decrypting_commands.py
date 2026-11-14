text = input()
decrypted_text = ""

command = input()
while command != "Finish":

    command = command.split()
    task = command[0]
    if task == "Replace":
        current_char = command[1]
        new_char = command[2]

        text = text.replace(current_char, new_char)
        print(text)
    elif task == "Cut":
        start_index = int(command[1])
        end_index = int(command[2])

        if start_index < 0 or end_index >= len(text) or start_index > end_index:
            print("Invalid indices!")

        else:
            text = text[:start_index] + text[end_index + 1:]
            print(text)
    elif task == "Make":
        sub_task = command[1]
        if sub_task =="Upper":
            text = text.upper()
            print(text)
        elif sub_task == "Lower":
            text = text.lower()
            print(text)
    elif task == "Check":
        string = command[1]
        if string in text:
            print(f"Message contains {string}")
        else:
            print(f"Message doesn't contain {string}")
    elif task == "Sum":
        start_index = int(command[1])
        end_index = int(command[2])

        if start_index < 0 or end_index >= len(text) or start_index > end_index:
            print("Invalid indices!")

        else:
            substring = text[start_index:end_index + 1]
            sum_of_ASCII = 0
            for char in substring:
                sum_of_ASCII += ord(char)
            print(sum_of_ASCII)

    command = input()