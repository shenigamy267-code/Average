MarkList= []
SubjectNumber= 1
TotalMarks= 0
print("Hi you !!\nYou are in a")

while True:
    SubjectsNumber = input("Please enter the number of subjects:")
    
    try:

        Number = int(SubjectsNumber)
        break
        
    except ValueError:
        print("Please enter a number!! ")

while SubjectNumber <= int(SubjectsNumber):
    while True:
       
        Subject= input(f"Subject No. {SubjectNumber} Mark:")
        try:
              Mark= float(Subject)
              MarkList.append(Mark)
              SubjectNumber += 1
              break
        except ValueError:
              print("Please enter a number!!")
for i in MarkList:
    TotalMarks += i
Average= TotalMarks / Number


SuccessRenge = Number*100

if TotalMarks >= SuccessRenge/2:
    Status= "Success"
else:
    Status= "failed"

print(f"The Average is {Average}\n Status: {Status}")
