import os

with open("employees.txt", "w") as f:
    f.write("Rahul\n")
    f.write("Priya\n")
    f.write("Amit\n")

print("Original File:")
with open("employees.txt", "r") as f:
    print(f.read())

with open("employees.txt", "a") as f:
    f.write("Sneha\n")
    f.write("Rohan\n")

print("Updated File:")
with open("employees.txt", "r") as f:
    print(f.read())

os.remove("employees.txt")

if not os.path.exists("employees.txt"):
    print("File deleted successfully")
else:
    print("File still exists")