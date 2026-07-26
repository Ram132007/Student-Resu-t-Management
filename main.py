import studentDataAdd as SDA
import AnalyseStudentData as ASD
while(True):
    print("Analyze and Add student Data")
    print("1 : Add student Data ")
    print("2 : Analyse Data  ")
    print("3 : Exit")
    select = int(input("Enter the Value : "))
    if(select==1):
        SDA.adddata()
    elif(select==2):
        ASD.AnalyzeData()
    elif(select==3):
        print("<------Thankyou for visiting ------>")
        break 
