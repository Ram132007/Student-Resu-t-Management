# # student result Analysis 
import pandas as pd
import dataValidation as DV
class Student :
    def __init__(self):
        self.studentRecords=pd.DataFrame(columns=['Name','PRN','Attendance',"CGPA"])
       
    def addStudent(self , Name , PRN , Attendance , CGPA):
        row = {"Name" :Name ,"PRN":PRN ,"Attendance":Attendance,"CGPA":CGPA}
       
        self.studentRecords=pd.concat([self.studentRecords,pd.DataFrame([row])] , ignore_index=True)
        self.studentRecords.index=range(1,len(self.studentRecords)+1)
    def UpgradeStudentData(self):
        PRN = int(input("Enter the PRN of Student that Data is Upgrage : "))
        for i in range(0,len(self.studentRecords["Name"])):
            if PRN == self.studentRecords.iloc[i]["PRN"] :
                print("1 : change Name of student \n 2 : Change Attendance of student \n 3 : Change CGPA of Student \n 4 : Exit ")
                select = int(input("Enter : "))
                if select == 1 :
                    Name = input("Enter the New Name : ")
                    while(not(DV.isName(Name))):
                        print("<---Enter the proper Name---> ")
                        Name=input("Enter the student Name : ")
                    self.studentRecords[ i ]["Name"]=Name 
                elif select == 2 :
                    Attendance = float(input("Enter the New Attendence : "))
                    while(not(DV.isAttendance(Attendance))):
                       print("<---Enter the proper Attendance---> ")
                       Attendance=float(input("Enter the Attendance of student : "))
                    self.studentRecords.at[i , "Attendance"]=Attendance
                elif select == 3 :
                    cgpa = float(input("Enter the NEW CGPA : "))
                    while(not(DV.isCGPA(cgpa))):
                     print("<---Enter the proper CGPA--->")
                     cgpa = float(input("Enter the CGPA of Student : "))
                    self.studentRecords.at[i , "CGPA"]=cgpa
                
    def showData(self):
        print("<=======student Information=======>")
        print(self.studentRecords)
    def savedata(self):
         self.studentRecords.to_csv("studentrecord.csv" , index_label=False)

def adddata():
 student = Student()
 while True :
    print("<-----Information------>")
    print("1 : Add student Data ")
    print("2 : Upgrade the student Data")
    print("3 : show data")
    print("4 : Save data")
    print("5 : Exit ")
    select = int(input("Enter the number :"))
    if(select==1):
        Name=input("Enter the student Name : ")
        while(not(DV.isName(Name))):
            print("<---Enter the proper Name---> ")
            Name=input("Enter the student Name : ")
        attend=float(input("Enter the Attendance of student : "))
        while(not(DV.isAttendance(attend))):
            print("<---Enter the proper Attendance---> ")
            attend=float(input("Enter the Attendance of student : "))
        cgpa = float(input("Enter the CGPA of Student : "))
        while(not(DV.isCGPA(cgpa))):
            print("<---Enter the proper CGPA--->")
            cgpa = float(input("Enter the CGPA of Student : "))
        PRN = int(input("Enter the Roll Number : "))
        student.addStudent(Name , PRN , attend , cgpa )
    elif(select==2):
        student.UpgradeStudentData()
    elif(select==3):
        student.showData()
    elif select == 4 :
        student.savedata()
    elif(select==5):
        print("<----Information store Successfully---->")
        break; 
       


