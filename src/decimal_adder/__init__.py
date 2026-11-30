# Importing this decimal package to helps us visualise what the values SHOULD look like in logs
from decimal import Decimal

# Define addition value + itereations as constants
STEP = 0.2
ITERATIONS = [10, 100, 1000, 10000, 100000]

# This func just adds 0.2 n amount of times to total and returns
def add_repeatedly(step, count):
    total = 0.0
    for x in range(count):
        total += step
    return total


def main() -> None:
    print(f"{'Iterations'}   {'Expected'}     {'Actual (float)'}           {'Error'}                    Exact match?")
    print("-" * 100)
    for n in ITERATIONS:
        # Exact expected value
        expected = Decimal("0.2") * n          
        actual = add_repeatedly(STEP, n)
        # Decimal(float) is the float's exact value
        error = Decimal(actual) - expected     
        print(f"{n}             {str(expected)}         {actual}        {float(error)}      {actual == float(expected)}")

    print("\n=== Why the error exists ===")
    print(f"0.2 is stored as exactly: {Decimal(0.2)}")
    print(f"0.1 + 0.2 == 0.3 ? {0.1 + 0.2 == 0.3}  (0.1 + 0.2 = {0.1 + 0.2})")


if __name__ == "__main__":
    main()