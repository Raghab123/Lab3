"""
File handling in Python:
1. Text file
2. Binary file

File:
- Named storage in secondary memory
- Used for permanent storage



"""
try:
    f = open("record.txt", "r")
    f.read()

except Exception as e:
    print(e)

finally:
    f.close()