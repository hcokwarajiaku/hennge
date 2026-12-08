
import sys


def main():
    data = sys.stdin.read().split()

    def process(index, remaining, results):
        if remaining == 0:
            return results

        x = int(data[index])
        values = list(map(int, data[index + 1:index + 1 + x]))

        if len(values) != x:
            results.append("-1")
        else:
            total = sum(y ** 4 for y in values if y <= 0)
            results.append(str(total))

        return process(index + x + 1, remaining - 1, results)

    n = int(data[0])
    results = process(1, n, [])

    sys.stdout.write("\n".join(results))


if __name__ == "__main__":
    main()
