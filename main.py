# Start Quiz: Allow users to start a quiz and answer a series of questions.
# Multiple-Choice Questions: Display questions with four answer options.
# Answer Validation: Check whether the selected answer is correct or incorrect.
# Score Calculation: Calculate and maintain the user's score.
# Instant Feedback: Display feedback after each answer.
# Question Navigation: Display questions one by one.
# Final Result: Show the total score, correct answers, and incorrect answers.
# Replay Quiz: Allow users to attempt the quiz again.
# Question Management: Store questions and answers using Python lists and dictionaries.
from storage import save_data,view_data,load_data
student={
    
}

quiz={
    "question1":{"question":"Which keyword is used to define a function in Python?",
     "option":["function","def","fun","define"],
     "answer":"def"},
    
    "question2":{
    "question":"Which data type stores key-value pairs?",
    "option":["list","tuple","dictionary","set"],
    "answer":"dictionary"},
    
    "question3":{
        "question":"What is the output of 10 == 10?",
        "option":["true","false","10","error"],
        "answer":"true"},
    
    "question4": {
    "question": "Which method is used to add an element to a list?",
    "option": ["insert()", "extend()", "append()", "add()"],
    "answer": "append()"},
    
    "question7": {
    "question": "What is the output of len('Python')?",
    "option": ["5", "6", "7", "Error"],
    "answer": "6"
    }}

def quiz_start():
    mark=0
    wrong_answer=0
    for i,data in enumerate(quiz.values(),start=1):
        
        print(i,data['question'])
        print("option1:",data["option"][0])
        print("option2:",data["option"][1])
        print("option3:",data["option"][2])
        print("option4:",data["option"][3])
        while(True):
            try:
                user_answer=int(input("enter your option"))
                if user_answer>0 and user_answer<5:
                    if data["option"][user_answer-1]==data["answer"]:
                        mark=mark+1
                        print("Your answer is correct")
                    else:
                        wrong_answer=wrong_answer+1
                        print("your answer is wrong")
                        print("Correct answer is",data["answer"])
                    break
                else:
                    print("enter option 1-4") 
            except ValueError:
                print("enter option number only")
    return mark,wrong_answer

def student_info(student_name):
    student[student_name]={
    "name":student_name,
    "student_dept":input("Enter your Department :"),
    "student_rollno":int(input("Enter your Roll No :")),
    "student_mark":[]}
        
def main():
    print("QUIZ PROGRAM CONTEST")
    print("-"*30)
    while(True):
        try:
            print("Choose the Option Here ")
            print("*"*30)
            choice=int(input("Enter 1 to start the quiz\nEnter 2 to see score\nEnter 3 for new student registeration\nChoose the option 4 to exit\n"))
            if choice==1:
                name1=input("Enter your name :")
                if name1 in student:
                    mark,wrong_answer=quiz_start()
                    student[name1]['student_mark'].append(mark)
                    save_data(student)
                    print("-"*20)
                    print("Total mark=",mark,"out of",len(quiz),"\nWrong answer=",wrong_answer)
                    print("-"*20)
                    print("Choose the option 1 to Re-Attempt the quiz")
                else:
                    print("\n ! Your name is Not registered Please Register \nChoose the option 3 to Register\n")
            elif choice==2:
                view_data()
            elif choice==3:
                print("\nnew student registeration")
                student_name = input("Enter your name: ")
                if student_name in student:
                    print("Student already registered")
                else:
                    student_info(student_name)
                    save_data(student)
                print("*"*20)
                print("Registeration completed \nChoose option 1 to start quiz\n")
            
            elif choice==4:
                print("Thank you for participating!")
                break
            else:
                print("Please Choose the option between(1 to 3)")
                
        except ValueError:
            print("enter option numbers only")
        
            
             
if __name__=="__main__":
    student=load_data()
    main()