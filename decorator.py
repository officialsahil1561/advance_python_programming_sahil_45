def decorator(func):
    # Wrapper function that adds extra functionality
    def wrapper():
        
        print("Before function call")

        
        func()

        
        print("After function call")

    
    return wrapper


@decorator
def greet():
    """Display a greeting message."""
    print("Hello")


greet()