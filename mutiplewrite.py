# Write a Python program to write multiple strings into a file.

lines=[
    "my name is tufel\n",
    "i am 29 year old\n",
    "i am currently studying python\n"
]

# write multiple string to file

with open("textfile.text","w") as file:
    file.writlines(lines)

print("multiple lines written to file sucessfully.")