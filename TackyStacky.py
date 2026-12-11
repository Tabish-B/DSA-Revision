#Array Implementation of Stack
class Stack:
    def __init__(self, Capacity = 1):
        # Top tracker index
        self.top = -1
        # Cells
        self.Capacity = Capacity
        #data Array
        self.A = []

    def push(self, data):
        # Stack is full but we still push
        if self.Capacity == self.top + 1:
            print("stack overflow")
            return
        # Move the top tracker to next cell
        self.top = self.top + 1
        # Add the data to self.top index
        self.A[self.top] = data

    def pop(self):
        # Stack is empty but we still pop
        if self.top == -1:
            print("underflow")
            return
        temp = self.A[self.top]
        self.top = self.top - 1
        

