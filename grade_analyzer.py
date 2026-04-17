scores = [88, 45, 92, 67, 73, 95, 81, 56, 78, 100, 62, 85, 90, 38, 71]

print("=" * 50)
print(f"\n{('Grading system started...').upper():-^50}\n")
print("=" * 50)
while True:
    # Counts how many students are in each letter grade category
    # and is tracked for the duration of this while loop so new additions
    # are tracked according to the for loop being incremented
    counter = 0
    counter_a = 0
    counter_b = 0
    counter_c = 0
    counter_d = 0
    counter_f = 0
    passing_scores = 0
    failing_scores = 0
    for score in scores:
        print(f"\nScore being graded...{score}")
        counter += 1

        if score >= 90:  # 90-100
            counter_a += 1
            passing_scores += 1
            print(f"\tGraded to A: {score}")

        elif score >= 80:  # 80-89
            counter_b += 1
            passing_scores += 1
            print(f"\tGraded to B: {score}")

        elif score >= 70:  # 70-79
            counter_c += 1
            passing_scores += 1
            print(f"\tGraded to C: {score}")

        elif score >= 60:  # 60-69
            counter_d += 1
            passing_scores += 1
            print(f"\tGraded to D: {score}")

        else:  # below 60
            counter_f += 1
            failing_scores += 1
            print(f"\tGraded to F: {score}")

    average_score = f"{(sum(scores) / counter):.1f}"
    total_scores_count = len(scores)
    highest_score = max(scores)
    lowest_score = min(scores)
    passing_percentage = f"({((passing_scores / total_scores_count) * 100):.2f}%)"
    failing_percentage = f"({((failing_scores / total_scores_count) * 100):.2f}%)"
    print("=" * 50)
    print(f"{'Grade Analyzer':-^50}")
    print("=" * 50)
    print(
        f"Total Scores: {total_scores_count}\nAverage: {average_score}",
        f"\nHighest: {highest_score}\nLowest: {lowest_score}",
        f"\nPassing: {passing_scores} {passing_percentage}",
        f"\nFailing: {failing_scores} {failing_percentage}",
        "\n\nGrade Distribution:",
        f"\nA: {counter_a} students\nB: {counter_b} students\nC: {counter_c} students",
        f"\nD: {counter_d} students\nF: {counter_f} students",
        sep="",
    )

    print("=" * 50)

    # prompting loop to add grade nested in core grade calculations.
    # I feel as I should've used functions here due to this starting to feel
    # complex
    while True:
        addition_prompt = input("Enter a score (or 'done' to finish): ")
        if addition_prompt.strip().lower() == "done":
            print(f"Final Average: {average_score}")
            print("Thanks for using this tool!!! Goodbye!")
            break
        else:
            try:
                add_score = int(addition_prompt)
                if add_score > 100:
                    print("That's too high of a score... try again")
                    continue
                elif add_score < 0:
                    print("That's too low of a score... try again")
                    continue
                else:
                    # scores is muttable. Be mindful of value/identity in mem
                    scores.append(int(add_score))
                    counter += 1
                    # needed to rebind average to its new value identity.
                    average_score = f"{(sum(scores) / counter):.1f}"
                    print(f"New Average: {average_score}")
            except ValueError:
                print("You must enter a number to add...")
                continue
    break


# ex...
# === Grade Analyzer ===
# Total scores: 15
# Average: 74.7
# Highest: 100
# Lowest: 38
# Passing: 12 (80.0%)
# Failing: 3 (20.0%)

# Grade Distribution:
# A: 4 students
# B: 3 students
# C: 3 students
# D: 2 students
# F: 3 students

# --- Add More Scores ---
# Enter a score (or 'done' to finish): 85
# Updated average: 75.4
# Enter a score (or 'done' to finish): done

# Final average: 75.4
