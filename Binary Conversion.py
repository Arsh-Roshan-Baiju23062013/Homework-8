binary = ""
decimal = int(input("Enter a positive whole number or a decimal and I will convert it: "))
if decimal >= 0:
    is_valid_input = True
else:
    print("Error: Please enter a positive whole number (or zero).")
current_num = decimal
if decimal == 0:
    binary = "0"
else:
    while current_num > 0:
        remainder = current_num % 2
        binary = str(remainder) + binary
        current_num = current_num // 2
print("The entered decimal number is: {}".format(decimal))
print("The binary number is: {}".format(binary))


    

