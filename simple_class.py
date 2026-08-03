class Simple:
    """
    A class to accept and display a user's name.
    """

    # Class variable
    var_input = ""

    def input_name(self):
        """
        Accept a name from the user and store it.

        Prompts the user to enter a name and stores the input
        in the instance variable.

        Returns:
            None
        """
        self.var_input = input("Enter the Name: ")

    def show_name(self):
        """
        Display the stored name.

        Prints the name entered by the user.

        Returns:
            None
        """
        print("Name:", self.var_input)


if __name__ == "__main__":
    """
    Program execution starts here.
    """
    simple = Simple()
    simple.input_name()
    simple.show_name()