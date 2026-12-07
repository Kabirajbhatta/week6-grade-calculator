"""Simple student grade calculator created for a programming lab."""


def calculate_average(scores):
    """Return the arithmetic mean of a non-empty list of scores."""
    if not scores:
        raise ValueError("At least one score is required.")
    for score in scores:
        validate_score(score)
    return sum(scores) / len(scores)


def validate_score(score):
    """Ensure a score is within the accepted range."""
    if not 0 <= score <= 100:
        raise ValueError("Score must be between 0 and 100.")
    return score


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


def prompt_for_score(number):
    """Keep prompting until the user enters a valid numeric score."""
    while True:
        try:
            score = float(input(f"Score {number}: "))
            return validate_score(score)
        except ValueError as error:
            print(f"Invalid input: {error}")


def main():
    print("Student Grade Calculator")
    name = input("Student name: ").strip()
    scores = []

    for number in range(1, 4):
        scores.append(prompt_for_score(number))

    average = calculate_average(scores)
    print(f"\n{name}'s average score is {average:.2f}")
    print(f"Final grade: {letter_grade(average)}")


if __name__ == "__main__":
    main()
