'''
file Handling:
is a process of
1.Creating files
2.resding the files
3.writing files
4.updating files
using python

why files handling?
data disappears after the program ends

with files:
1.store data perm
2.data sharing possible
3.reports/logs can be genarated

types of flies ???
Text files:
1. .text
2. .csv
3. .py
4. .json
2.Binary Files:
1.Images
2.videos
3.pdf's

#Opening the files
Syntax:

file = open("Filename","mode")
file
mode            meaning
r               Read
w               write
a               Append
x               create
r+              read+write
w+              write+read
a+              append+read
rb              read binary
wb              writebinary
'''

file = open("data.txt","r")
print(file)

#cerates file if not exist
#delet the old and add new content

#append - mode: adds the data at end 
file = open (r "C:\Users\Admin\Desktop\N.SWETHA\exception handling\data.txt"."a")
file.write("\n welcome")
file.close()

#creat 
#file=open("newfile.txt","x")

#with open()

with open ("newfile.t","r") as file:
    print(file.read())
#automatic closing


#student record system
name = input("enter student name")
marks = input ("enter marks")
with open("newfile.txt","a") as file:
    file.write(name + ""+ marks + "\n")
    print("record saved")

'''
CSV -->Comma Seperated values
used:excel,reportrs,database

example:
name,age,branch
swetha,21,aiml
'''

import csv
with open("students.csv","w",newline="")as file:
    writer = csv.writer(file)
    writer.writerow(["Name","Age","Branch"])
    writer.writerow(["swetha",21,"AIML"])
    writer.writerow(["santhi",21,"AIML"])


    #binary file handling
    file = open("Image.jpeg","rb")
    data = file.read()
    print(data)
    file.close()

    '''
    Task:2 Count the lines in a file
    lines = len(file.readlines())
    print(lines)


    task:3 search a word in a file 
    word = input("Enter the word")
    with open("data.txt","r") as file:
         content = file.read()
         if word in content:
            print("word Found")
        else:
            print(No word)


   Task:4 Copy one file to another
     with open ("frist.txt","r") as file1:
          context=file1.read()
      with open("second.txt","w") as file2:
      file2.write(content) 
    print("file copied successfully")
    '''
   # task :5 count characters in a file
   with open("new.txt","r") as file:
        count=file.read()  
        character = len(count)  
        print(character)


'''
Student Record Mangement:
A collage wants to maintain student
record permanentaly
write a python program to
1.accept student_name and marks
2.store records in a file
named students.txt
3.dislay all recorde
4.handle file exception properly
'''

class StudentManager:
     def add_studnt(self):
          try:
               name = input("Name")
               marks = input("Marks")
               with open("student.txt","a") as file:
                    file.write(name+" "+ marks)
                    print("Records added")
          except Exception as e:
               print(e)
          def display_record(self):
               try:
                    with open("student.txt","r") as file:
                         content = file.read()
                         print("Student Records:")
                         print(content)
                except FileNotFoundError as e:
                    print obj = StudentManger()      
                    obj.add_student()
                    obj.display()