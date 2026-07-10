file=open("student.txt","r")
total=0
count=0
print("\n Student with marks above 75:")

for line in file:
    data=line.split()
    name=data[0]
    marks=int(data[1])
    total=total+marks
    count=count+1

    if marks>75:
        print(name,"-",marks)

average=total/count
print("\n Average Marks:",average)

file.close()