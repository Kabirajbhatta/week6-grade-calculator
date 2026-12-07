"""Simple student grade calculator created for a programming lab."""


def calculate_average(scores):
    """Return the arithmetic mean of a non-empty list of scores."""
    return sum(scores) / len(scores)


def letter_grade(average):
    """Convert a numeric average into a letter grade."""
    if average >= 85:
        return "HD"
    if average >= 75:
        return "D"
    if average >= 65:
        return "C"
    if average >= 50:
        return "P"
    return "F"


def main():
    print("Student Grade Calculator")
    name = input("Student name: ").strip()
    scores = []

    for number in range(1, 4):
        score = float(input(f"Score {number}: "))
        scores.append(score)

    average = calculate_average(scores)
    print(f"\n{name}'s average score is {average:.2f}")
    print(f"Final grade: {letter_grade(average)}")


if __name__ == "__main__":
    main()
