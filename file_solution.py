from pathlib import Path



# question 1
print(Path.cwd())
my_file = Path('files') / 'data.txt'

print(Path.home())

# question 2
check = Path.exists("notes.txt")
if check:
    print("Exists")
else:
    with open("notes.txt","w") as f:
        f.write("this is a new file that was created by pathlib")
    with open("notes.txt", "r") as f:
        content = f.read()
        print(content)

# question 3
path = Path("documents/reports/annual_report.pdf")
print(path.name)
print(path.stem)
file_type = path.name.split(".")
file_type = f".{file_type[1]}"
print(file_type)
print(path.parents[1])
print(path.parent)