choice = int(input("1. Square\n2. Rectangle\n3. Circle\n 4. Triangle\nEnter your choice: "))

if choice == 1:
    side = float(input("Enter the side length of the square: "))
    area = side ** 2
    print(f"The area of the square is: {area}")

elif choice == 2:
    length = float(input("Enter the length of the rectangle: "))
    width = float(input("Enter the width of the rectangle: "))
    area = length * width
    print(f"The area of the rectangle is: {area}")

elif choice == 3:
    radius = float(input("Enter the radius of the circle: "))
    area = 3.14 * radius ** 2
    print(f"The area of the circle is: {area}")

elif choice == 4:
    base = float(input("Enter the base of the triangle: "))
    height = float(input("Enter the height of the triangle: "))
    area = 0.5 * base * height
    print(f"The area of the triangle is: {area}")