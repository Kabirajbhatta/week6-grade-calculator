# Student Grade Calculator

A small Python command-line program used to demonstrate the GitHub workflow for the Week 6 activity.

## Features

- asks for a student's name and three assessment scores;
- calculates the average and Australian university-style letter grade;
- rejects non-numeric scores and values outside 0–100; and
- includes automated unit tests.

## Run the program

```bash
python3 grade_calculator.py
```

Run the tests with:

```bash
python3 -m unittest -v
```

## Week 6 GitHub activity

This repository demonstrates:

1. creating and publishing a GitHub repository;
2. checking file status after code changes;
3. committing separate improvements; and
4. pushing the updated project to GitHub.

## Changes demonstrated

- **Change 1:** Added a letter-grade result and unit tests.
- **Change 2:** Added input validation for non-numeric and out-of-range scores.

Each improvement has its own commit so the development history is easy to review.

## What I learned

This activity showed how Git tracks changes across a project. `git status` identifies modified and new files before a commit. Small, descriptive commits make the history easier to understand, while pushing publishes local work to GitHub so it can be backed up, shared, and reviewed. I also learned that tests are useful when changing code because they verify that existing behaviour still works.
