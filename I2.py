# Language: Python 
# IDE: Thonny
#
# Instructions for Compilation, Building, and Execution:
# 1. Ensure Python is installed on your system.
# 2. Save this script "I2.py'.
# 3. To run the program, open a terminal or command prompt and navigate to the directory where the script is saved.
# 4. Type the following command to execute the program:
#    I2.py
# 5. The program will prompt you to enter the filename of a file to process, and you must ensure the file exists in the directory.
#
# If any issues arise, ensure that the necessary files (e.g., 'MyMatrix.txt') are available in the working directory. This program uses basic Python packages,
# which should be installed by default with Python 3.x.

# Author: Aaron Little
# Date: March 7, 2025
# Course: CS 4500
# Description: This program processes a given file, calculates Hi, Lo, and Med values from a line of integers,
# classifies them as 'Hi', 'Med', or 'Lo', and saves the results to a new file. Additionally, if a file 'MyMatrix.txt' exists,
# it reads a matrix from it, transposes the matrix, and saves the result to a new file called 'Transposed.txt'.
#
# Central Data Structure:
# - List of integers: Represents the values in the input file that are classified as 'Hi', 'Med', or 'Lo'.
# - 2D List (Matrix): Represents a matrix structure read from the 'MyMatrix.txt' file.
#
# External Files:
# - Input file (specified by the user): Contains a list of comma-separated integers.
# - MyMatrix.txt (if exists): Contains a matrix to be transposed.
# - Output files:
#   - A classification file: Contains the classification of the input integers.
#   - Transposed.txt (if 'MyMatrix.txt' exists): Contains the transposed matrix.
#
# No external resources were used for development other than the Python documentation available at:
# https://docs.python.org/3/
#
# This code is designed to handle basic file input/output operations, perform simple calculations, and handle edge cases
# such as empty or invalid input files.

import os

def get_filename():
    """
    Prompts the user for a valid filename until an existing file is provided.
    
    Returns:
        str: The name of the valid file entered by the user.
    """
    while True:
        filename = input("Enter the filename: ")
        if os.path.exists(filename):
            return filename
        print(f"Error: '{filename}' does not exist. Please try again.")

def process_line(line):
    """
    Processes a line from the file, converting it into a list of non-negative integers.
    
    Parameters:
        line (str): A string containing comma-separated values to be processed.
        
    Returns:
        list: A list of integers if valid; None if invalid (e.g., non-integer or negative values).
    """
    try:
        numbers = list(map(int, line.strip().split(',')))  # Ensure numbers are comma-separated
        if len(numbers) < 2 or any(n < 0 for n in numbers):  # Validate non-negative integers
            return None
        return numbers
    except ValueError:
        return None

def classify_values(numbers, hi, lo, med):
    """
    Classifies values as 'Hi', 'Med', or 'Lo' based on the given thresholds.
    
    Parameters:
        numbers (list): A list of integers to be classified.
        hi (int): The highest value in the list (Hi threshold).
        lo (int): The lowest value in the list (Lo threshold).
        med (float): The median value (Med threshold).
        
    Returns:
        list: A list of strings ("Hi", "Med", "Lo") classifying the integers.
    """
    return ["Med" if num == med else ("Hi" if num > med else "Lo") for num in numbers]

def transpose_matrix(rows):
    """
    Transposes a given 2D matrix (list of lists).
    
    Parameters:
        rows (list): A 2D list representing the matrix to be transposed.
        
    Returns:
        list: A 2D list representing the transposed matrix.
    """
    return list(zip(*rows))

def main():
    """
    Main function to drive the program.
    It gets a filename from the user, processes the first line of the file to classify integer values,
    and transposes a matrix if 'MyMatrix.txt' exists.
    """
    print("This program processes a file, calculates Hi, Lo, Med values, and classifies integers.")
    input("Press ENTER to continue.")

    # Get filename from user
    filename = get_filename()

    # Read file and process first line
    with open(filename, 'r') as f:
        line = f.readline().strip()
        if not line:  # Handle empty file
            print("Error: File is empty. Please try again.")
            return
        
        numbers = process_line(line)
        if not numbers:
            print("Invalid data format in file. Please try again.")
            return

    # Calculate Hi, Lo, Med
    hi, lo = max(numbers), min(numbers)
    med = (hi + lo) / 2
    print(f"Hi is {hi}\nLo is {lo}\nAverage is {med:.3f}")

    # Write classifications to new file
    new_filename = f"HiMedLo_{os.path.splitext(filename)[0]}.txt"
    classifications = classify_values(numbers, hi, lo, med)
    
    with open(new_filename, 'w') as f:
        f.write(" ".join(classifications) + "\n")

    print(f"Classification written to {new_filename}")

    # Process MyMatrix.txt if it exists
    if os.path.exists("MyMatrix.txt"):
        with open("MyMatrix.txt", 'r') as f:
            lines = [line.strip() for line in f if line.strip()]  # Remove empty lines
            rows = [list(map(int, row.split(','))) for row in lines]

        # Validate matrix dimensions
        if len(rows) < 2 or any(len(row) != len(rows[0]) for row in rows):
            print("Error: Matrix rows don't match or invalid format.")
            return

        # Transpose and write to file
        transposed = transpose_matrix(rows)
        with open("Transposed.txt", 'w') as f:
            for row in transposed:
                f.write(" ".join(map(str, row)) + "\n")

        print("Matrix transposed and saved to Transposed.txt")
    else:
        print("MyMatrix.txt not found. Skipping matrix processing.")

    input("Press ENTER to exit.")

if __name__ == "__main__":
    main()