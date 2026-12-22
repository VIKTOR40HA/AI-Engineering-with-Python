class MoneyNotEnoughError(Exception):
    pass


class PINCodeError(Exception):
    pass


class UnderageTransactionError(Exception):
    pass


class MoneyIsNegativeError(Exception):
    pass


pin_code, balance, age = input().split(", ")

pin_code = int(pin_code)
balance = float(balance)
age = int(age)

while True:
    command = input()

    if command == "End":
        break

    command = command.split("#")

    if command[0] == "Send Money":
        money = float(command[1])
        entered_pin = int(command[2])

        if money > balance:
            raise MoneyNotEnoughError(
                "Insufficient funds for the requested transaction"
            )

        if entered_pin != pin_code:
            raise PINCodeError("Invalid PIN code")

        if age < 18:
            raise UnderageTransactionError(
                "You must be 18 years or older to perform online transactions"
            )

        balance -= money

        print(f"Successfully sent {money:.2f} money to a friend")
        print(f"There is {balance:.2f} money left in the bank account")

    elif command[0] == "Receive Money":
        money = float(command[1])

        if money < 0:
            raise MoneyIsNegativeError(
                "The amount of money cannot be a negative number"
            )

        received_money = money / 2
        balance += received_money

        print(f"{received_money:.2f} money went straight into the bank account")