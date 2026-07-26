import pandas as pd 
import numpy as np 
class StudentAnalyzer :
    def __init__(self ):
        self.studentRecord = pd.read_csv("studentrecord.csv")

        self.studentRecord.index=range(1,self.studentRecord.index.size+1,1)
        self.failStudent = pd.DataFrame(columns=["Name","Attendance","CGPA"])
        self.topStudent  = pd.DataFrame(columns=["Name","Attendance","CGPA"])
    def failStudentList(self):
        print("<------Fail Student List------>")
        print("<------------------------------>\n")

        for row in range(0,len(self.studentRecord["CGPA"])):
            if(self.studentRecord.iloc[row]["CGPA"]<5 or self.studentRecord.iloc[row]["Attendance"]<75):
                print(self.studentRecord.iloc[row])
                Name=str(self.studentRecord.iloc[row]["Name"])
                Attendance=float(self.studentRecord.iloc[row]["Attendance"])
                CGPA=float(self.studentRecord.iloc[row]["CGPA"])
                self.saveFailList(Name , Attendance , CGPA )
                print("<------------------------------>\n")
        self.failStudent.index = range(1,len(self.failStudent)+1)
        self.failStudent.to_csv("studentfaill.csv")
    def saveFailList(self , Name , Attendance , CGPA ):
        row = pd.DataFrame([{"Name":Name,"Attendance":Attendance,"CGPA":CGPA}])
        self.failStudent = pd.concat([self.failStudent,row],ignore_index=True)
    def topStudentList(self):
        LIST = self.studentRecord.nlargest(10,"CGPA")
        self.topStudent = LIST
        print(LIST)
        self.topStudent.to_csv("topstudent.csv")

def AnalyzeData():
  student = StudentAnalyzer()
  while(True):
    print("<------------Student Avalable Data------------>")
    print("1 : Top student list ")
    print("2 : Fail Student List")
    print("3 : Exit")
    select = int(input("Enter the number : "))
    if(select==1):
        student.topStudentList()
    elif(select == 2):
        student.failStudentList()
    else:
        print(" Analysis Done Succesfully")
        break


         