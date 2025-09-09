print("Hi, this is a simple report card system that helps you with your student's report card")

name= input("Input the name of your student: ")
subject1= input("Input the first subject: ")
subject2= input("Input the second subject: ")
subject3= input("Input the third subject: ")
subject4= input("Input the fourth subject: ")
subject5= input("Input the fifth subject: ")

class ReportCard:
    def __init__(self, name, subject1, subject2, subject3, subject4, subject5):
        self.name=name
        self.subject1=subject1
        self.subject2=subject2
        self.subject3=subject3
        self.subject4=subject4
        self.subject5=subject5

    score1=float(input(f"What did {name} score in {subject1}? "))
    score2=float(input(f"What did {name} score in {subject2}? "))
    score3=float(input(f"What did {name} score in {subject3}? "))
    score4=float(input(f"What did {name} score in {subject4}? "))
    score5=float(input(f"What did {name} score in {subject5}? "))
    
    def reports(score1, score2, score3, score4, score5):
        results= {subject1:score1,
             subject2:score2,
             subject3:score3,
             subject4:score4,
             subject5:score5}
        return results
    
    def average(score1, score2, score3, score4, score5):
        return (score1+ score2+ score3+ score4+ score5)/5
        
    
    decide= int(input("Click 1 to see the results alone. Click 2 to only check the average. Click 3 to see the results and average."))
    if decide==1:
        print(reports(score1, score2, score3, score4, score5))
    elif decide==2:
        print(average(score1, score2, score3, score4, score5))
    elif decide==3:
        print(f"Here are the results of {name}:")
        print (reports(score1, score2, score3, score4, score5))
        print(f"The average of the results is: {average(score1, score2, score3, score4, score5)}")

