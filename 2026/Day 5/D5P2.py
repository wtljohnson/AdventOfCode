# First, define every possible button
def appender(value : int, n : int) -> int:
    return n if value == 0 else int(str(value) + str(n))

def multiplier(value : int, n : int) -> int:
    return value * n

def divisor(value : int, n : int) -> int:
    return value // n

def replacer(value : int, a : int, b : int) -> int: # Replace a with b
    return int(str(value).replace(str(a), str(b)))

def octaler(value : int) -> int:
    return int(oct(value)[2:])

def backspace(value : int) -> int:
    return 0 if len(str(value)) <= 1 else int(str(value)[:-1])

def inputParser() -> list[str]:
    data : str = ""
    buttonStrings : list[str] = []

    with open("2026/Day 5/buttons.txt") as f:
        data = f.read()

    # Get all the strings of the buttons
    startIndex = 0
    for idx, char in enumerate(data):
        if char == '[':
            startIndex = idx
            continue

        if char == ']':
            buttonStrings.append(data[startIndex + 1:idx])

    return buttonStrings

def buttonPresser(value : int, button : str) -> int:
    if button.isdigit():
        return appender(value, int(button))

    if '*' in button:
        return multiplier(value, int(button[1:]))

    if '/' in button:
        return divisor(value, int(button[1:]))

    if '->' in button:
        return replacer(value, int(button[0]), int(button[3]))

    if button == "oct":
        return octaler(value)

    if button == "bksp":
        return backspace(value)

    raise Exception("Unkown button pressed")
    

def findPossibleNumbers(buttons : list[str]) -> set[int]:
    possibleNumbers : set[int] = {0}
    setLength = 0

    while len(possibleNumbers) > setLength:
        setLength = len(possibleNumbers)
        newPossibleNumbers = set()
        for number in possibleNumbers:
            for button in buttons:
                val = buttonPresser(number, button)
                if val <= 9999:
                    newPossibleNumbers.add(val)

        for num in newPossibleNumbers:
            possibleNumbers.add(num)

            
    return possibleNumbers
    

if __name__ == "__main__":
    buttons = inputParser()
    print(sum(findPossibleNumbers(buttons)))