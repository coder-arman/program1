student=input("student name")
roll=int(input("enter student roll no."))
marks=int (input("enter student marks"))
if (marks>=300 and marks<500):
    result="1st division"
elif (marks>=225 and marks<300):
    result="2nd division"
elif (marks>=165 and marks<225):
    result="3rd division"
else:
    result="this student is fail"
print("student name",student )
print("student roll no.",roll)
print("student achived marks",marks)
print("",result)