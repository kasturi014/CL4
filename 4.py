#Develop a MapReduce program to find the grades of students

from collections import defaultdict

# ---------------- MAPPER ----------------
def mapper(student_scores):

    mapped = []

    for student_id, score in student_scores:
        mapped.append((student_id, score))

    return mapped


# ---------------- SHUFFLE & SORT ----------------
def shuffle_sort(mapped_data):

    grouped = defaultdict(list)

    for student_id, score in mapped_data:
        grouped[student_id].append(score)

    return grouped


# ---------------- REDUCER ----------------
def reducer(grouped_data):

    grades = {}

    for student_id, scores in grouped_data.items():

        avg_score = sum(scores) / len(scores)

        if avg_score >= 80:
            grade = 'A'

        elif avg_score >= 60:
            grade = 'B'

        elif avg_score >= 40:
            grade = 'C'

        else:
            grade = 'D'

        grades[student_id] = grade

    return grades


# ---------------- DRIVER PROGRAM ----------------
def main():

    student_scores = []

    n = int(input("Enter number of students: "))

    for _ in range(n):

        student_id = int(input("Enter Student ID: "))
        score = float(input("Enter Score: "))

        student_scores.append((student_id, score))

    # Map Phase
    mapped_data = mapper(student_scores)

    # Shuffle Phase
    grouped_data = shuffle_sort(mapped_data)

    # Reduce Phase
    grades = reducer(grouped_data)

    # Display Result
    print("\nStudent Grades:")

    for student_id, grade in grades.items():
        print(f"Student {student_id} : Grade {grade}")


if __name__ == "__main__":
    main()