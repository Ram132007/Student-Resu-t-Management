def isName(name):
    for ch in name:
        if ch == ' ':
            continue
        elif not ch.isalpha():
            return False
    return True
def isCGPA(cgpa):
    if cgpa>=0 and cgpa<=10:
        return True 
    else:
        return False 
def isAttendance(Attendance):
    if(Attendance>0 and Attendance<=100):
        return True 
    else:
        return False

