import svgwrite
from drawLib import drawSquare, drawCircle, saveSvg


def main():
    print("Program starting.")
    dwg = svgwrite.Drawing()

    while True:
        print("Options:")
        print("1 - Draw square")
        print("2 - Draw circle")
        print("3 - Save svg")
        print("0 - Exit")
        choice = input("Your choice: ")

        if choice == "1":
            print("Insert square")
            left = int(input("- Left edge position: "))
            top = int(input("- Top edge position: "))
            side = int(input("- Side length: "))
            fill = input("- Fill color: ")
            stroke = input("- Stroke color: ")
            drawSquare(dwg, left, top, side, fill, stroke)
        elif choice == "2":
            print("Insert circle")
            x = int(input("- Center X coord: "))
            y = int(input("- Center Y coord: "))
            radius = int(input("- Radius: "))
            fill = input("- Fill color: ")
            stroke = input("- Stroke color: ")
            drawCircle(dwg, x, y, radius, fill, stroke)
        elif choice == "3":
            filename = input("Insert filename: ")
            print(f'Saving file to "{filename}"')
            if input("Proceed (y/n)?: ").lower() == "y":
                saveSvg(dwg, filename)
                print("Vector saved successfully!")
        elif choice == "0":
            print("Exiting program.")
            break
        else:
            print("Invalid choice.")
        print()

    print("\nProgram ending.")


if __name__ == "__main__":
    main()
