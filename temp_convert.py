#!/usr/bin/env python3
# Created by: Mignonne Gihozo
# Created on: 2026-12-07
# This program converts Celsius to Fahrenheit.


def main():
    # input
    try:
        celsius = float(input("Enter the temperature in Celsius: "))

        # process
        fahrenheit = (celsius * 9 / 5) + 32

        # output
        print(f"{celsius}°C is equal to {fahrenheit}°F.")
    except ValueError:
        print("Invalid input.")


if __name__ == "__main__":
    main()
