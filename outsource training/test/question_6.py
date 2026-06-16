try:
    with open("report.txt", "w") as f:
        f.write("Rahul-85\n")
        f.write("Priya-90\n")
        f.write("Rohan-78\n")
        f.write("Sneha-92\n")
        f.write("Amit-65\n")

    with open("report.txt", "r") as f:
        print("Students with marks > 80")

        for line in f:
            name, marks = line.strip().split("-")

            if int(marks) > 80:
                print(name, marks)

except FileNotFoundError:
    print("File not found")

finally:
    print("Program completed")