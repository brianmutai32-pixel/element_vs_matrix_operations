import sys
import numpy as np

x=np.array([1,2,3,4])
y=np.array([4,5,6,7])


a=x.reshape(2, 2)
print("Matrix A:\n", a)

b=y.reshape(2, 2)
print("Matrix B:\n", b)


def add(x,y):
    return x+y

def sub(x,y):
    return x-y

def mul_matrix(a, b):
    return a*b

def main():
    print("Addition:", add(x, y))
    print("Subtraction:", sub(x, y))
    print("Multiplication:", mul_matrix(a, b))
    return 0


if __name__ == '__main__':
    sys.exit(main())