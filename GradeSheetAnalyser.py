import numpy as np
np.random.seed(42)

marks = np.random.randint(0,101, size = (30,5))
print(marks)

total_marks = marks.sum(axis = 1)
print(f"total marks of each student: {total_marks}")

avg_marks = marks.mean(axis = 1)
print(f"avg marks of each student: {avg_marks}")

avg_submarks = marks.mean(axis = 0)
subjects = ["Maths","Physics","Chemistry","English", "Computer Science"]
for subj, avg in zip(subjects, avg_submarks):
    print(f"{subj} : {avg:.2f}")

reshaped = marks.reshape(6,25)
print(reshaped.shape)

back = reshaped.reshape(30,5)
print(np.array_equal(marks, back))

rank_order = np.argsort(total_marks)[::-1]
print(f"top five students(index):",rank_order[:5]) 
print(f"top five students marks:", total_marks[rank_order[:5]])