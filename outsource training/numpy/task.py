import numpy as np
number=np.array([1,2,3,4,5,6,7,8,9])
print(number+5)

import numpy as np

# Q1. Create an Array
arr = np.array([10, 20, 30, 40, 50])
print("Q1:", arr)

# Q2. Access Elements
arr = np.array([5, 10, 15, 20, 25])
print("\nQ2:")
print("First Element:", arr[0])
print("Last Element:", arr[-1])
print("Third Element:", arr[2])

# Q3. Modify Elements
arr = np.array([1, 2, 3, 4, 5])
arr[2] = 100
print("\nQ3:", arr)

# Q4. Array Length
arr = np.array([11, 22, 33, 44, 55])
print("\nQ4: Length =", len(arr))

# Q5. Add 10
arr = np.array([1, 2, 3, 4, 5])
print("\nQ5:", arr + 10)

# Q6. Multiply by 5
arr = np.array([2, 4, 6, 8])
print("\nQ6:", arr * 5)

# Q7. Square Numbers
arr = np.array([1, 2, 3, 4, 5])
print("\nQ7:", arr ** 2)

# Q8. Find Sum
marks = np.array([80, 70, 90, 60, 85])
print("\nQ8: Total Marks =", np.sum(marks))

# Q9. Find Average
print("\nQ9: Average =", np.mean(marks))

# Q10. Highest and Lowest
arr = np.array([45, 90, 23, 67, 88])
print("\nQ10:")
print("Maximum =", np.max(arr))
print("Minimum =", np.min(arr))

# Q11. Zeros Array
print("\nQ11:", np.zeros(10))

# Q12. Ones Array
print("\nQ12:", np.ones(8))

# Q13. Range 1 to 10
print("\nQ13:", np.arange(1, 11))

# Q14. Even Numbers
print("\nQ14:", np.arange(2, 21, 2))

# Q15. Create Matrix
arr = np.array([[1, 2],
                [3, 4]])
print("\nQ15:")
print(arr)

# Q16. Access Elements from 2D Array
arr = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

print("\nQ16:")
print("20 =", arr[0, 1])
print("60 =", arr[1, 2])

# Q17. Shape of Array
arr = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

print("\nQ17: Shape =", arr.shape)

# Q18. Student Marks Analysis
marks = np.array([78, 85, 92, 67, 88])

print("\nQ18:")
print("Total Marks =", np.sum(marks))
print("Average Marks =", np.mean(marks))
print("Highest Marks =", np.max(marks))
print("Lowest Marks =", np.min(marks))

# Q19. Add 5 Grace Marks
print("\nQ19:", marks + 5)

# Q20. Students Scoring More Than 80
print("\nQ20:", marks[marks > 80])

# Mini Project - Student Result Analyzer
marks = np.array([78, 85, 92, 67, 88, 95, 72])

print("\nMini Project")
print("Total Marks:", np.sum(marks))
print("Average:", np.mean(marks))
print("Highest:", np.max(marks))
print("Lowest:", np.min(marks))
print("Students above 80:", marks[marks > 80])

# Bonus Challenge
arr = np.array([10, 20, 30, 40, 50])

new_arr = arr * 2

print("\nBonus Challenge")
print("New Array:", new_arr)
print("Average:", np.mean(new_arr))