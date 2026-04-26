import argparse
from calculator import Calculator 
from history import History

def main():
    parser = argparse.ArgumentParser(description="Calculator CLI")
    parser.add_argument("--action", required=True, help="Action to perform: calculate, get-history")
    parser.add_argument("--operation", help="Operation in format: number,operator,number (e.g. 3,plus,9)")
    args = parser.parse_args()

    calculator = Calculator()
    if args.action == "calculate":
        if not args.operation:
            print("Operation is required for calculate action")
            return
        result = calculator.calculate(args.operation)
        print(f"Result: {result}")
    elif args.action == "get-history":

        history_manager = History()
        history = history_manager.get_history()
        for entry in history:
            print(entry)
    else:
        print("Invalid action. Use 'calculate' or 'get-history'.")


if __name__ == "__main__":
    main()
