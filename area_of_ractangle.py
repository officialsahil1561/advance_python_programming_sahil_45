class Area:
    """
    A class to calculate the area of a rectangle.
    """

    def __init__(self):
        """
        Initialize the rectangle dimensions.
        """
        self.length = float(input("Enter length   : "))
        self.breadth = float(input("Enter breadth  : "))

    def calculate_area(self):
        """
        Calculate and display the area of the rectangle.

        Returns:
            float: Area of the rectangle.
        """
        area = self.length * self.breadth
        print(f"\nArea of Rectangle = {area}")
        return area


if __name__ == "__main__":
    rectangle = Area()
    rectangle.calculate_area()