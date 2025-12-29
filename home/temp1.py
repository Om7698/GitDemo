class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        return None

    def is_empty(self):
        return len(self.items) == 0

# Function to reverse a string using a stack
def reverse_string(input_string):
    stack = Stack()

    # Push all characters of the string onto the stack
    for char in input_string:
        stack.push(char)

    # Pop characters from the stack to reverse the string
    reversed_string = ''
    while not stack.is_empty():
        reversed_string += stack.pop()

    return reversed_string

# Example usage
original = "hello"
reversed_str = reverse_string(original)

print("Original String:", original)
print("Reversed String:", reversed_str)
