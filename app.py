def main():
    print("--- Addition Program ---")
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        
        addition = num1 + num2
        print(f"Result of Addition: {addition}")
    except ValueError:
        print("Please enter valid numbers.")

if __name__ == "__main__":
    main()