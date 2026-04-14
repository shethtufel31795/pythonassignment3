# Write a Python program to handle file exceptions and use the finally block for closing the file

try:
    file = open("textfile.txt", "r")
    
    content = file.read()
    print(content)

# File not found error
except FileNotFoundError:
    print("Error: File not found!")

# Any other file-related error
except Exception as e:
    print("An error occurred:", e)

# Finally block to close the file
finally:
    try:
        file.close()
        print("File closed successfully.")
    except:
        print("File was not opened, so cannot close.")
