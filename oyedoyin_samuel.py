

import statistics
import random
from collections import Counter
import re

# Actual color data from the HTML page
# I convert the data to an list to compatatitable for my work and gave it a variable name , i also made it universal variable to be able to call it anywhere i need it

color_data = {
"MONDAY": "GREEN, YELLOW, GREEN, BROWN, BLUE, PINK, BLUE, YELLOW, ORANGE, CREAM, ORANGE, RED, WHITE, BLUE, WHITE, BLUE, BLUE, BLUE, GREEN",
"TUESDAY": "ARSH, BROWN, GREEN, BROWN, BLUE, BLUE, BLEW, PINK, PINK, ORANGE, ORANGE, RED, WHITE, BLUE, WHITE, WHITE, BLUE, BLUE, BLUE",
"WEDNESDAY": "GREEN, YELLOW, GREEN, BROWN, BLUE, PINK, RED, YELLOW, ORANGE, RED, ORANGE, RED, BLUE, BLUE, WHITE, BLUE, BLUE, WHITE, WHITE",
"THURSDAY": "BLUE, BLUE, GREEN, WHITE, BLUE, BROWN, PINK, YELLOW, ORANGE, CREAM, ORANGE, RED, WHITE, BLUE, WHITE, BLUE, BLUE, BLUE, GREEN",
"FRIDAY": "GREEN, WHITE, GREEN, BROWN, BLUE, BLUE, BLACK, WHITE, ORANGE, RED, RED, RED, WHITE, BLUE, WHITE, BLUE, BLUE, BLUE, WHITE"
}
#Function for parsing color to remove the any excess space using strip and split to seperate with ,
def parse_colors(color_string):

    return [color.strip() for color in color_string.split(',')]

#Function to flatten color: i decleared all the color into a single list
def flatten_colors(color_dict):
    all_colors = []
    for day, color_string in color_dict.items():
        colors = parse_colors(color_string)
        all_colors.extend(colors)
    return all_colors

def clean_colors(colors):
    cleaned = []
    for color in colors:
        color = color.strip().upper()
    # Handle common typos in the data
        if color == "BLEW":
            color = "BLUE"
        elif color == "ARSH":
            color = "ASH"
                # add to the empty list using 
        cleaned.append(color)

    return cleaned



#Question 1: Which color of shirt is the mean color?
#Function get mean color to sort 
def get_mean_color(colors):
    sorted_colors = sorted(colors)
    mean_index = len(sorted_colors) // 2
    return sorted_colors[mean_index]

# Question 2: Which color is mostly worn throughout the week?
#Function to get the most frequnent color using mode
def get_mode_color(colors):
    color_counts = Counter(colors)
    return color_counts.most_common(1)[0]



# Question 3: Which color is the median?
#Function to get color which  is  the middle value after sorting
def get_median_color(colors):


    sorted_colors = sorted(colors)
# checking length of sorted color
    n = len(sorted_colors)
#using if statement 
    if n % 2 == 1:
        return sorted_colors[n // 2]
    else:
# For even length, return the color at the lower middle position
        return sorted_colors[(n // 2) - 1]


# Question 4:
# Function to Convert colors to numerical values for variance calculation
def get_color_variance(colors):

# Assign numeric values to each unique color

    unique_colors = sorted(list(set(colors)))
    color_to_num = {color: idx for idx, color in enumerate(unique_colors)}
    numeric_values = [color_to_num[color] for color in colors]
    return statistics.variance(numeric_values)



#QUESTION 5:
# function to check Probability that a randomly chosen color is red
def probability_of_red(colors):
    color_counts = Counter(colors)
    total_colors = len(colors)
    red_count = color_counts.get("RED", 0)
    return red_count / total_colors if total_colors > 0 else 0

# Question 6: Generate SQL to save colours and their frequencies in postgresql database
def save_to_database_sql(colors):
    color_counts = Counter(colors)


    print("-- SQL commands to create table and insert data")
    print("\n-- Create table")
    print("""CREATE TABLE IF NOT EXISTS color_frequencies (
        id SERIAL PRIMARY KEY,
        color VARCHAR(50) UNIQUE NOT NULL,
        frequency INTEGER NOT NULL
        );
        """)
    print("\n-- Insert color frequencies")
    for color, frequency in sorted(color_counts.items()):
        print(f"INSERT INTO color_frequencies (color, frequency) VALUES ('{color}', {frequency})")
        print(f"ON CONFLICT (color) DO UPDATE SET frequency = {frequency};")
    return color_counts


# Question 7 (BONUS): Recursive searching algorithm
def recursive_search(numbers, target, index=0):


    if index >= len(numbers):
        return -1


    if numbers[index] == target:
        return index

    return recursive_search(numbers, target, index + 1)

# Question 8: Generate random 4 digits of 0s and 1s and convert to base 10
def generate_and_convert_binary():

# # Generate 4 random binary digits
    binary_digits = [random.randint(0, 1) for _ in range(4)]
    binary_string = ''.join(map(str, binary_digits))


    # Convert to base 10
    decimal_value = int(binary_string, 2)

    return binary_string, decimal_value

# Question 9: Sum the first 50 fibonacci sequence
def sum_fibonacci(n):
    if n <= 0:
        return 0


    fib_sum = 0
    a, b = 0, 1

    for _ in range(n):
        fib_sum += a
        a, b = b, a + b

    return fib_sum

# Function to Display the original color data in a formatted table
def display_color_table(color_dict):

    print("\n" + "-" * 20)
    print("DATA LIST FROM HTML")
    print("-" * 20)
    for day, colors in color_dict.items():
        print(f"\n{day}:")
        print(f"  {colors}")
#Main  function to test  the code
def test():
    print("-" * 20)
    print("OYEDOYIN SAMUEL PYTHON DEVELOPER TEST SOLUTION")
    print("-" * 20)


# Display original data
display_color_table(color_data)

# Flatten and clean the color data
all_colors = flatten_colors(color_data)
all_colors = clean_colors(all_colors)

print("\n" + "-" * 20)
print(f"Total colors analyzed: {len(all_colors)}")
print(f"Unique colors: {len(set(all_colors))}")
print("-" * 20)

# Question 1: Mean color
print("\n" + "-" * 20)
print("1. MEAN COLOR")
print("-" * 20)
mean_color = get_mean_color(all_colors)
print(f"The mean color is: {mean_color}")

# Question 2: Most worn color (Mode)
print("\n" + "-" * 20)
print("2. MOST WORN COLOR (MODE)")
print("-" * 20)
mode_color, mode_count = get_mode_color(all_colors)
print(f"The most worn color is: {mode_color}")
print(f"Frequency: {mode_count} times out of {len(all_colors)} total")
print(f"Percentage: {(mode_count/len(all_colors)*100):.2f}%")

# Question 3: Median color
print("\n" + "-" * 20)
print("3. MEDIAN COLOR")
print("-" * 20)
median_color = get_median_color(all_colors)
print(f"The median color is: {median_color}")

# Question 4: Variance (BONUS)
print("\n" + "-" * 20)
print("4. COLOR VARIANCE (BONUS)")
print("-" * 20)
variance = get_color_variance(all_colors)
print(f"The variance of colors is: {variance:.4f}")

# Question 5: Probability of red (BONUS)
print("\n" + "-" * 20)
print("5. PROBABILITY OF RED COLOR (BONUS)")
print("-" * 20)
prob_red = probability_of_red(all_colors)
color_counts = Counter(all_colors)
red_count = color_counts.get("RED", 0)
print(f"Number of RED occurrences: {red_count}")
print(f"Total colors: {len(all_colors)}")
print(f"Probability of choosing RED: {prob_red:.4f} ({prob_red*100:.2f}%)")

# Question 6: Save to database
print("\n" + "-" * 20)
print("6. SAVE TO POSTGRESQL DATABASE")
print("-" * 20)
save_to_database_sql(all_colors)

# Display all color frequencies
print("\n" + "-" * 20)
print("COLOR FREQUENCY DISTRIBUTION")
print("-" * 20)
color_counts = Counter(all_colors)
print(f"\n{'Color':<15} {'Frequency':<10} {'Percentage'}")
print("-" * 45)
for color, count in sorted(color_counts.items(), key=lambda x: x[1], reverse=True):
    percentage = (count / len(all_colors)) * 100
    print(f"{color:<15} {count:<10} {percentage:>6.2f}%")

# Question 7: Recursive search (BONUS)
print("\n" + "-" * 20)
print("7. RECURSIVE SEARCH ALGORITHM (BONUS)")
print("-" * 20)
test_numbers = [5, 12, 23, 7, 45, 18, 34, 90, 67, 3, 88]
print(f"Sample list: {test_numbers}")

try:
    search_input = input("\nEnter a number to search (or press Enter for 23): ")
    search_target = int(search_input) if search_input.strip() else 23
except ValueError:
    search_target = 23

result = recursive_search(test_numbers, search_target)

if result != -1:
    print(f"Number {search_target} found at index {result}")
else:
    print(f" Number {search_target} not found in the list")

# Question 8: Random binary to decimal
print("\n" + "-" * 20)
print("8. RANDOM BINARY TO DECIMAL CONVERSION")
print("-" * 20)
print("Generating 5 random 4-digit binary numbers:\n")
for i in range(5):
    binary, decimal = generate_and_convert_binary()
    print(f"  {i+1}. {binary} (binary) = {decimal:>2} (decimal)")

# Question 9: Sum of Fibonacci sequence
print("\n" + "-" * 20)
print("9. SUM OF FIRST 50 FIBONACCI NUMBERS")
print("-" * 20)
fib_sum = sum_fibonacci(50)
print(f"Sum of first 50 Fibonacci numbers: {fib_sum:,}")

# Show first 10 Fibonacci numbers as example
print("\nFirst 10 Fibonacci numbers: ", end="")
a, b = 0, 1
fibs = []
for _ in range(10):
    fibs.append(a)
    a, b = b, a + b
print(", ".join(map(str, fibs)))

print("\n" + "-" * 20)
print("PROGRAM TEST COMPLETED SUCCESSFULLY!")
print("-" * 20)



test()