import calculator

def main():
    a = 10
    b = 5

    sum_result = calculator.add(a, b)
    difference_result = calculator.subtract(a, b)

    print(f"The sum of {a} and {b} is: {sum_result}")
    print(f"The difference of {a} and {b} is: {difference_result}")


main()
