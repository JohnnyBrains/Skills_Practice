import math
from typing import Union, Optional


class ScientificCalculator:
    """A scientific calculator with advanced math operations."""
    
    def __init__(self):
        self.last_result = 0
        self.history = []
    
    def add(self, a: Union[int, float], b: Union[int, float]) -> float:
        """Addition: a + b"""
        result = a + b
        self._record(f"{a} + {b}", result)
        return result
    
    def subtract(self, a: Union[int, float], b: Union[int, float]) -> float:
        """Subtraction: a - b"""
        result = a - b
        self._record(f"{a} - {b}", result)
        return result
    
    def multiply(self, a: Union[int, float], b: Union[int, float]) -> float:
        """Multiplication: a * b"""
        result = a * b
        self._record(f"{a} * {b}", result)
        return result
    
    def divide(self, a: Union[int, float], b: Union[int, float]) -> float:
        """Division: a / b"""
        if b == 0:
            raise ValueError("Cannot divide by zero!")
        result = a / b
        self._record(f"{a} / {b}", result)
        return result
    
    def modulo(self, a: Union[int, float], b: Union[int, float]) -> float:
        """Modulo: a % b"""
        if b == 0:
            raise ValueError("Cannot perform modulo with zero!")
        result = a % b
        self._record(f"{a} % {b}", result)
        return result
    
    def power(self, base: Union[int, float], exponent: Union[int, float]) -> float:
        """Power: base ^ exponent"""
        result = base ** exponent
        self._record(f"{base} ^ {exponent}", result)
        return result
    
    def sqrt(self, a: Union[int, float]) -> float:
        """Square root: √a"""
        if a < 0:
            raise ValueError("Cannot compute square root of negative number!")
        result = math.sqrt(a)
        self._record(f"√{a}", result)
        return result
    
    def sin(self, angle_degrees: float) -> float:
        """Sine (angle in degrees)"""
        angle_radians = math.radians(angle_degrees)
        result = math.sin(angle_radians)
        self._record(f"sin({angle_degrees}°)", result)
        return result
    
    def cos(self, angle_degrees: float) -> float:
        """Cosine (angle in degrees)"""
        angle_radians = math.radians(angle_degrees)
        result = math.cos(angle_radians)
        self._record(f"cos({angle_degrees}°)", result)
        return result
    
    def tan(self, angle_degrees: float) -> float:
        """Tangent (angle in degrees)"""
        angle_radians = math.radians(angle_degrees)
        result = math.tan(angle_radians)
        self._record(f"tan({angle_degrees}°)", result)
        return result
    
    def log10(self, a: Union[int, float]) -> float:
        """Logarithm base 10"""
        if a <= 0:
            raise ValueError("Logarithm undefined for non-positive numbers!")
        result = math.log10(a)
        self._record(f"log₁₀({a})", result)
        return result
    
    def ln(self, a: Union[int, float]) -> float:
        """Natural logarithm"""
        if a <= 0:
            raise ValueError("Natural logarithm undefined for non-positive numbers!")
        result = math.log(a)
        self._record(f"ln({a})", result)
        return result
    
    def factorial(self, n: int) -> int:
        """Factorial: n!"""
        if not isinstance(n, int) or n < 0:
            raise ValueError("Factorial is only defined for non-negative integers!")
        result = math.factorial(n)
        self._record(f"{n}!", result)
        return result
    
    def absolute(self, a: Union[int, float]) -> float:
        """Absolute value: |a|"""
        result = abs(a)
        self._record(f"|{a}|", result)
        return result
    
    def negate(self, a: Union[int, float]) -> float:
        """Negate: -a"""
        result = -a
        self._record(f"-({a})", result)
        return result
    
    def use_last_result(self) -> float:
        """Get the last calculated result"""
        return self.last_result
    
    def _record(self, expression: str, result: float) -> None:
        """Record operation in history"""
        self.last_result = result
        self.history.append(f"{expression} = {result}")
    
    def show_history(self) -> None:
        """Display calculation history"""
        if not self.history:
            print("No history yet!")
            return
        print("\n=== Calculation History ===")
        for i, entry in enumerate(self.history, 1):
            print(f"{i}. {entry}")
        print("===========================\n")
    
    def clear_history(self) -> None:
        """Clear calculation history"""
        self.history = []
        self.last_result = 0
        print("History cleared!")


def print_menu():
    """Display the calculator menu"""
    print("""
╔════════════════════════════════════════╗
║     SCIENTIFIC CALCULATOR              ║
╚════════════════════════════════════════╝

Basic Operations:
  1. Add (+)              2. Subtract (-)      3. Multiply (*)
  4. Divide (/)           5. Modulo (%)        6. Power (^)

Advanced Functions:
  7. Square Root (√)      8. Absolute Value    9. Negate (-)
  10. Sine (sin)          11. Cosine (cos)     12. Tangent (tan)
  13. Log₁₀               14. Natural Log      15. Factorial (!)

Utilities:
  16. Use Last Result     17. Show History     18. Clear History
  0. Exit

""")


def get_float_input(prompt: str) -> float:
    """Get a float input from user with validation"""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a valid number.")


def get_int_input(prompt: str) -> int:
    """Get an integer input from user with validation"""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a valid integer.")


def main():
    """Main calculator loop"""
    calc = ScientificCalculator()
    
    while True:
        print_menu()
        choice = input("Enter your choice (0-18): ").strip()
        
        try:
            if choice == '0':
                print("Thank you for using Scientific Calculator! Goodbye!")
                break
            
            elif choice == '1':
                a = get_float_input("Enter first number: ")
                b = get_float_input("Enter second number: ")
                result = calc.add(a, b)
                print(f"Result: {result}\n")
            
            elif choice == '2':
                a = get_float_input("Enter first number: ")
                b = get_float_input("Enter second number: ")
                result = calc.subtract(a, b)
                print(f"Result: {result}\n")
            
            elif choice == '3':
                a = get_float_input("Enter first number: ")
                b = get_float_input("Enter second number: ")
                result = calc.multiply(a, b)
                print(f"Result: {result}\n")
            
            elif choice == '4':
                a = get_float_input("Enter dividend: ")
                b = get_float_input("Enter divisor: ")
                result = calc.divide(a, b)
                print(f"Result: {result}\n")
            
            elif choice == '5':
                a = get_float_input("Enter first number: ")
                b = get_float_input("Enter second number: ")
                result = calc.modulo(a, b)
                print(f"Result: {result}\n")
            
            elif choice == '6':
                base = get_float_input("Enter base: ")
                exponent = get_float_input("Enter exponent: ")
                result = calc.power(base, exponent)
                print(f"Result: {result}\n")
            
            elif choice == '7':
                a = get_float_input("Enter number: ")
                result = calc.sqrt(a)
                print(f"Result: {result}\n")
            
            elif choice == '8':
                a = get_float_input("Enter number: ")
                result = calc.absolute(a)
                print(f"Result: {result}\n")
            
            elif choice == '9':
                a = get_float_input("Enter number: ")
                result = calc.negate(a)
                print(f"Result: {result}\n")
            
            elif choice == '10':
                angle = get_float_input("Enter angle in degrees: ")
                result = calc.sin(angle)
                print(f"Result: {result}\n")
            
            elif choice == '11':
                angle = get_float_input("Enter angle in degrees: ")
                result = calc.cos(angle)
                print(f"Result: {result}\n")
            
            elif choice == '12':
                angle = get_float_input("Enter angle in degrees: ")
                result = calc.tan(angle)
                print(f"Result: {result}\n")
            
            elif choice == '13':
                a = get_float_input("Enter number: ")
                result = calc.log10(a)
                print(f"Result: {result}\n")
            
            elif choice == '14':
                a = get_float_input("Enter number: ")
                result = calc.ln(a)
                print(f"Result: {result}\n")
            
            elif choice == '15':
                n = get_int_input("Enter non-negative integer: ")
                result = calc.factorial(n)
                print(f"Result: {result}\n")
            
            elif choice == '16':
                last = calc.use_last_result()
                print(f"Last result: {last}\n")
            
            elif choice == '17':
                calc.show_history()
            
            elif choice == '18':
                calc.clear_history()
            
            else:
                print("Invalid choice! Please select a valid option.\n")
        
        except ValueError as e:
            print(f"Error: {e}\n")
        except Exception as e:
            print(f"An unexpected error occurred: {e}\n")


if __name__ == "__main__":
    main()
