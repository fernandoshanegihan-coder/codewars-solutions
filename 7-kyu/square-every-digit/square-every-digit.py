def square_digits(num):
    digits = [int(i) for i in str(num)]
    squares = [str(i**2) for i in digits]
    return int("".join(squares))
​