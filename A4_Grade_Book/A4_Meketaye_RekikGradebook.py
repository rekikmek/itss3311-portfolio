# GRADE BOOK 
# ==============================================================
# ITSS 3311 - Assignment 4: Student Grade Book Lookup
# Student Name: Rekik Meketaye
# Date: 09/21/2026
# File: grade_book_lookup.py
#
# Description:
# Looks up a student in a grade book dictionary. If found,
# reports stats. If not found, offers to add the student.
# Uses: dictionaries, lists, sum(), len(), max(), sorted()
# ==============================================================

# A dictionary with 3 students with 3 quiz scores.
gradebook = {
    "Gelila" : [89,76,90],
    "Kidus" : [72,95,88],
    "Girma" : [97,91,89],
}

# Ask for a Name 
name = input("Enter student's name: ")

# Check if name is a key in grade book
if name in gradebook:
    scores = gradebook[name]
    # If the student is found calculate the average and highest score.
    average = sum(scores) / len(scores)
    highest = max(scores)
    # Count scores that are above the average.
    above_count = 0 

    for score in scores:
        if score > average:
            above_count = above_count + 1

    # Create new list sorted from highest to lowest
    sorted_scores = sorted(scores, reverse = True)

    # Print the students's grade report.
    print(f"{name}: {scores}")
    print(f"Average: {average:.2f}")
    print(f"Highest: {highest}")
    print(f"Scores above average: {above_count}")
    print(f"Sorted (higest to lowest): {sorted_scores}")

else:
    # Tell user the students name is not found
    print(f"{name} was not found.")
    # Ask if the user wants to add the student.
    choice = input("Would you like to add this student (Y/N):")

    if choice.upper() == "Y" :
        #Ask for the students scores
        raw_scores = input("Enter scores separated by commas: ")
        # Convert the scores into integers.
        scores = [int(score) for score in raw_scores.split(",")]
        # Add the student in the grade book
        gradebook[name] = scores
        print(f"{name} added!")

        # Calculate the average and highest score.
        average = sum(scores) / len(scores)
        highest = max(scores)

        # Count scores that are above the average.
        above_count = 0 
        for score in scores:
            if score > average:
                above_count = above_count + 1

        # create a new list sorted from highest to lowest.
        sorted_scores = sorted(scores, reverse = True)

        # Print the new student's garde report
        print(f"{name}: {scores}")
        print(f"Average: {average:.2f}")
        print(f"Highest: {highest}")
        print(f"Scores above average: {above_count}")
        print(f"Sorted (highest to lowest): {sorted_scores}")

