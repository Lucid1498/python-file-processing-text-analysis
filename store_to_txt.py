# store to text file

# This script processes a text file containing numbers and performs operations on them.
def process_numbers(file_name):
    try:
        # Opening the file and reading its contents
        with open(file_name, 'r') as file:
            lines = file.readlines()

        # Extracting first two numbers
        numbers = [float(line.strip()) for line in lines[:2]]
        if len(numbers) < 2:
            raise ValueError("The file must contain at least two numbers.")

        # Division
        try:
            temp = numbers[0] / numbers[1]
            print(f"Result of division (temp): {temp}")
        except ZeroDivisionError:
            print("Error: Cannot divide by zero.")
            return

        # Adding temp + 1
        with open(file_name, 'a') as file:
            file.write(f"\n{temp + 1}")

    except FileNotFoundError:
        print(f"Error: The file '{file_name}' was not found.")
    except ValueError as ve:
        print(f"Error: {ve}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# Implementation on numbers.txt
if __name__ == "__main__":
    file_name = "data/numbers.txt"
    process_numbers(file_name)
