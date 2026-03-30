with open('Homework.txt', 'w') as file:
    file.write('Homework is an important part of the learning process as it allows students to practice and reinforce what they have learned in class. It helps to develop critical thinking skills, time management, and responsibility. Homework can also provide an opportunity for students to explore topics in more depth and to seek help from teachers or peers when needed.')

file.close()

with open('Homework.txt', 'r') as file:
    data = file.readlines()
    print("Words in the file:")    
    for line in data:
        words = line.split()
        for word in words:
            print(word) 
file.close()
