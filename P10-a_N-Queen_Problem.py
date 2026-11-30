
def solve_n_queens(n):
    board = [
        [0] * n
        for _ in range(n)
    ]

    def is_safe(row, col):
        for i in range(row):
            if board[i][col] == 1:
                return False

        i, j = row - 1, col - 1

        while i >= 0 and j >= 0:
            if board[i][j] == 1:
                return False
            i -= 1
            j -= 1

        i, j = row - 1, col + 1

        while i >= 0 and j < n:
            if board[i][j] == 1:
                return False
            i -= 1
            j += 1

        return True

    def solve(row):
        if row == n:
            return True

        for col in range(n):
            if is_safe(row, col):
                board[row][col] = 1

                if solve(row + 1):
                    return True

                board[row][col] = 0

        return False

    if solve(0):
        for row in board:
            print(" ".join(map(str, row)))
    else:
        print("No Solution Exists")


n = 4

print("Name: ARPIT VINODCHANDRA PATEL")
print("Roll No.26PG030204")
print("N-Queens Solution:")

solve_n_queens(n)
