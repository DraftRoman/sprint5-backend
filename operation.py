
class Operation: 
    def __init__(self, number1: float, number2: float) -> float:
        self.number1 = number1
        self.number2 = number2
    def divide(self):
        if self.number2 == 0:
            raise ValueError("Cannot divide by zero")
        return self.number1 / self.number2
    def multiply(self):
        return self.number1 * self.number2
    def plus(self):
        return self.number1 + self.number2
    def minus(self):
        return self.number1 - self.number2
    
    