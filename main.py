def sort(width: int, height: int, length: int, mass: int) -> str:
    is_bulky, is_heavy = False, False

    volume = width * height * length
    
    if width >= 150 or height >= 150 or length >= 150 or volume >= 1000000:
        is_bulky = True

    if mass >= 20:
        is_heavy = True
    
    if is_bulky and is_heavy:
        return "REJECTED"
    elif not is_bulky and not is_heavy:
        return "STANDARD"
    elif is_heavy or is_bulky:
        return "SPECIAL"

if __name__ == "__main__":
    while True:
        width = int(input("Enter the width (cms): "))
        height = int(input("Enter the height (cms): "))
        length = int(input("Enter the length (cms): "))
        mass = int(input("Enter the mass (kgs): "))

        if width <= 0 or height <= 0 or length <= 0 or mass <= 0:
            print("\nInvalid input. Please enter positive values for width, height, length, and mass.")
            print("--------------------------------\n")
            continue
        
        stack = sort(width, height, length, mass)
        print(f"\nThe stack is {stack}")
        print("--------------------------------\n")

        if width == 0 and height == 0 and length == 0 and mass == 0:
            break
        