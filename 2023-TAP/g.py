from sys import stdin, stdout

input, print = stdin.readline, stdout.write


def main():
    N = int(input())
    A = []
    for _ in range(N):
        A.append(tuple(map(int, input().split())))

    print(" ".join(map(str, A)))


main()
