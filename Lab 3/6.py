"""Write a function student_profile(**kwargs) that prints the key-value pairs passed (e.g., name, age,
grade). Call it with at least three named arguments."""

def student_profile(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

# Call the function with at least three named arguments
student_profile(name="Ananya", age=17, grade="A")