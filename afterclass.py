with open('file1', 'w') as file:
    file.write("Hi! I am Rumaisa and I am 13 yrs old and I am in grade 5 and my favorite subject is math")
file.close()

with open('file1', 'r') as file:
    data = file.readlines()
    print("Words in this file are: ")
    for line in data:
        word = line.split()
        print(word)
file.close()          