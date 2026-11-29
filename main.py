def collectByte(PPrompt: str) -> int:
    Value = int(input(PPrompt))  # برای "hello" یا "3.14" ValueError می‌دهد
    if Value < 0 or Value > 255:
        raise ValueError("Out of range")
    return Value

def main() -> None:
    print("Program starting.")
    try:
        Red = collectByte("Insert red: ")
        Green = collectByte("Insert green: ")
        Blue = collectByte("Insert blue: ")
    except ValueError:
        print("Couldn't perform the designed task due to the invalid input values.")
    else:
        print("RGB Details:")
        print("- Red {} ({:08b})".format(Red, Red))
        print("- Green {} ({:08b})".format(Green, Green))
        print("- Blue {} ({:08b})".format(Blue, Blue))
        print("- Hex #{:02x}{:02x}{:02x}".format(Red, Green, Blue))
    print("Program ending.")
    return None

if __name__ == "__main__":
    main()