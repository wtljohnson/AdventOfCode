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

# The pain of brute-forcing D4P1 has use!
def findAllKLength(alphabet : list[str], k : int) -> list[list[str]]:
    options : list[str] = []
    n = len(alphabet)

    findAllKLengthRecursive(options, alphabet, "", n, k)

    return [[x for x in option.split(";") if x != ""] for option in options]

def findAllKLengthRecursive(list : list[str], alphabet : list[str], prefix : str, n : int, k : int):
    # Base case
    if k == 0:
        list.append(prefix)
        return

    for i in range(n):
        newPrefix = prefix + ";" + alphabet[i]
        findAllKLengthRecursive(list, alphabet, newPrefix, n, k - 1)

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
    value : int = 0
    possibleNumbers : set[int] = {0}
    possibleCombos : list[list[str]] = []

    # Generate combos
    for i in range(1,4):
        possibleCombos.extend(findAllKLength(buttons, i))

    for combo in possibleCombos:
        value = 0
        for button in combo:
            value = buttonPresser(value, button)
        possibleNumbers.add(value)

    return possibleNumbers
    

if __name__ == "__main__":
    buttons = inputParser()
    print(sum(findPossibleNumbers(buttons)))