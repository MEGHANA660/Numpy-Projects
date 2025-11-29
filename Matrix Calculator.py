import numpy as np

def get_matrix():
    r = int(input("Enter number of rows: "))
    c = int(input("Enter number of columns: "))
    print("Enter matrix elements row-wise:")
    elements = []
    for _ in range(r):
        row = list(map(float, input().split()))
        elements.append(row)
    return np.array(elements)

def add_matrices(A, B):
    return A + B

def subtract_matrices(A, B):
    return A - B

def multiply_matrices(A, B):
    return A @ B    # matrix multiplication

def scalar_multiply(A, k):
    return A * k

def transpose_matrix(A):
    return A.T

def determinant_matrix(A):
    return np.linalg.det(A)

def inverse_matrix(A):
    return np.linalg.inv(A)

def rank_matrix(A):
    return np.linalg.matrix_rank(A)


def main():
    while True:
        print("\n---- MATRIX CALCULATOR ----")
        print("1. Add Matrices")
        print("2. Subtract Matrices")
        print("3. Multiply Matrices")
        print("4. Scalar Multiplication")
        print("5. Transpose")
        print("6. Determinant")
        print("7. Inverse")
        print("8. Rank")
        print("9. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 9:
            print("Exiting...")
            break

        if choice in [1, 2, 3]:  
            print("Enter Matrix A:")
            A = get_matrix()
            print("Enter Matrix B:")
            B = get_matrix()

            if choice == 1:
                print("Result:\n", add_matrices(A, B))
            elif choice == 2:
                print("Result:\n", subtract_matrices(A, B))
            else:
                print("Result:\n", multiply_matrices(A, B))

        elif choice == 4:
            A = get_matrix()
            k = float(input("Enter scalar: "))
            print("Result:\n", scalar_multiply(A, k))

        elif choice == 5:
            A = get_matrix()
            print("Transpose:\n", transpose_matrix(A))

        elif choice == 6:
            A = get_matrix()
            print("Determinant:", determinant_matrix(A))

        elif choice == 7:
            A = get_matrix()
            print("Inverse:\n", inverse_matrix(A))

        elif choice == 8:
            A = get_matrix()
            print("Rank:", rank_matrix(A))

        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
