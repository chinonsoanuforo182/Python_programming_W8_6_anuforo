import svgwrite
from svgwrite.shapes import Rect, Circle


def draw_square(dwg):
    print("Insert square")

    x = int(input("Left edge position: "))
    y = int(input("Top edge position: "))
    side = int(input("Side length: "))
    fill = input("Fill color: ")
    stroke = input("Stroke color: ")

    square = Rect(
        insert=(x, y),
        size=(side, side),
        fill=fill,
        stroke=stroke
    )

    dwg.add(square)


def draw_circle(dwg):
    print("Insert circle")

    x = int(input("Center X position: "))
    y = int(input("Center Y position: "))
    radius = int(input("Radius: "))
    fill = input("Fill color: ")
    stroke = input("Stroke color: ")

    circle = Circle(
        center=(x, y),
        r=radius,
        fill=fill,
        stroke=stroke
    )

    dwg.add(circle)


def save_svg(dwg):
    filename = input("Insert filename: ")

    print(f'Saving file to "{filename}"')

    answer = input("Proceed (y/n)?: ")

    if answer.lower() == "y":
        dwg.filename = filename
        dwg.save(pretty=True, indent=2)
        print("Vector saved successfully!")


def main():
    print("Program starting.")

    dwg = svgwrite.Drawing()

    while True:
        print("\nOptions:")
        print("1 - Draw square")
        print("2 - Draw circle")
        print("3 - Save svg")
        print("0 - Exit")

        choice = input("Your choice: ")

        if choice == "1":
            draw_square(dwg)

        elif choice == "2":
            draw_circle(dwg)

        elif choice == "3":
            save_svg(dwg)

        elif choice == "0":
            print("Exiting program.")
            break

        else:
            print("Invalid choice.")

    print("\nProgram ending.")


main()
