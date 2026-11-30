import numpy as np


def calculate(l1):
    if len(l1) < 9:
        raise ValueError("List must contain nine numbers")
    arr = np.array(l1).reshape(3, 3)
    ans = {
        "mean": [
            arr.mean(axis=0).tolist(),
            arr.mean(axis=1).tolist(),
            arr.mean().item(),
        ],
        "variance": [
            arr.var(axis=0).tolist(),
            arr.var(axis=1).tolist(),
            arr.var().item(),
        ],
        "standard deviation": [
            arr.std(axis=0).tolist(),
            arr.std(axis=1).tolist(),
            arr.std().item(),
        ],
        "max": [arr.max(axis=0), arr.max(axis=1), arr.max().item()],
        "min": [arr.min(axis=0), arr.min(axis=1), arr.min().item()],
        "sum": [arr.sum(axis=0)],
    }

    return ans


def main():
    input = [0, 1, 2, 3, 4, 5, 6, 7, 8]
    result = calculate(input)
    print(result)


if __name__ == "__main__":
    main()
