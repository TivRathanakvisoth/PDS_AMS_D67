# Define a recursive function 'factorial' that takes 'n' and tracks call nesting with 'depth' (starts at 0).
def factorial(n, depth=0):
    # Create 2 spaces per depth level so printed lines visually show how deep we are in the call stack.
    indent = "  " * depth
    
    # Print when this function call starts ("going down" / pushed onto the stack).
    print(f"{indent}factorial({n}) called")
    
    # Base case (stopping condition): if n is 1 or less, stop calling itself further.
    if n <= 1:
        print(f"{indent}base case -> return 1")
        # Return 1 immediately so the waiting calls above can start unwinding.
        return 1
    
    # Recursive case: pause this call and wait for factorial(n - 1) at depth + 1 to return a value.
    result = n * factorial(n - 1, depth + 1)
    
    # Unwinding step: once factorial(n - 1) finishes, multiply by n and print the returned result.
    print(f"{indent}factorial({n}) returns {result}")
    
    # Send 'result' back down to whichever call was waiting for this one (or to the caller).
    return result

# Start the recursion with n = 4 and depth = 0 (produces 4 * 3 * 2 * 1 = 24).
factorial(4)