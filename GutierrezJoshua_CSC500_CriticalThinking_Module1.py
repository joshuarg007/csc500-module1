#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Filename: GutierrezJoshua_CSC500_CriticalThinking_Module1.py
Author: Joshua R. Gutierrez
Date: October 6, 2025
Version: 1.0
Description: A Python program that finds the sum, difference, 
product, and quotient of two numbers using user input   
"""

# --- Part 1: Addition and Subtraction ---
num1 = float(input("Enter the first number (num1): "))
num2 = float(input("Enter the second number (num2): "))

# Addition
sum = num1 + num2
# Subtraction
difference = num1 - num2

print("\n--- Part 1: Addition and Subtraction ---")
print(f"{num1} + {num2} = {sum}")
print(f"{num1} - {num2} = {difference}")

# --- Part 2: Multiplication and Division ---
# Multiplication
product = num1 * num2

# Division (check for division by zero)
if num2 != 0:
    quotient = num1 / num2
    print("\n--- Part 2: Multiplication and Division ---")
    print(f"{num1} * {num2} = {product}")
    print(f"{num1} / {num2} = {quotient}")
else:
    print("\n--- Part 2: Multiplication and Division ---")
    print(f"{num1} * {num2} = {multiplication}")
    print("Division by zero is not allowed.")
