from operation import Operation 
from enums.operation_enum import OperationEnum
from history import History

class Calculator:
    def calculate(self, operation):
        try:
            num1, operator,num2 = operation.split(',')
            num1 = float(num1)
            operator = operator.strip().lower()
            num2 = float(num2)
            match operator:
                case OperationEnum.PLUS.value:
                    result = Operation(num1, num2).plus()
                case OperationEnum.MINUS.value:
                    result = Operation(num1, num2).minus()
                case OperationEnum.MULTIPLY.value:
                    result = Operation(num1, num2).multiply()
                case OperationEnum.DIVIDE.value:
                    if num2 == 0:
                        raise ValueError("Cannot divide by zero")
                    result = Operation(num1, num2).divide()
                case _:
                    raise ValueError("Invalid operator, use plus, minus, multiply, or divide")

            history_log = History()
            history_log.add_entry(f"{num1} {operator} {num2} = {result}")
            return result
        except Exception as e:
            return str(e)

    # def get_history(self):
    #     return self.history