def main():
    print("--- Math Operations Program ---")
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        
        addition = num1 + num2
        multiplication = num1 * num2
        
        print(f"Result of Addition: {addition}")
        print(f"Result of Multiplication: {multiplication}")
    except ValueError:
        print("Please enter valid numbers.")

if __name__ == "__main__":
    main()