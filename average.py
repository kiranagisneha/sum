def main():
    scores = input("Enter scores separated by spaces: ").split()
    scores = list(map(float, scores))

    total = sum(scores)
    average = total / len(scores)

    print("\n--- Results from main/master branch ---")
    print(f"Sum of scores: {total}")
    print(f"Average of scores: {average:.2f}")

if __name__ == "__main__":
    main()
