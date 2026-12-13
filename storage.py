def save_data(student):
    with open("stud_data.txt", "w") as file:
        for name, data in student.items():
            marks = ",".join(map(str, data["student_mark"]))
            file.write(
                f"{name}|{data['student_dept']}|{data['student_rollno']}|{marks}\n")
    print("Student data saved successfully!")
    
def load_data():
    student = {}
    try:
        with open("stud_data.txt", "r") as file:
            for line in file:
                name, dept, rollno, marks = line.strip().split("|")
                student[name] = {
                    "name": name,
                    "student_dept": dept,
                    "student_rollno": int(rollno),
                    "student_mark": list(map(int, marks.split(","))) if marks else []
                }

    except FileNotFoundError:
        print("No previous student data found")
    return student    


def view_data():
    st_name = input("Enter your name: ")
    try:
        with open("stud_data.txt", "r") as file:
            for line in file:
                name, dept, rollno, marks = line.strip().split("|")
                if name.lower() == st_name.lower():
                    print("Name:", name)
                    print("Department:", dept)
                    print("Roll No:", rollno)
                    if marks:
                        for i, mark in enumerate(marks.split(","), start=1):
                            print(f"Attempt {i}: {mark} out of 5")
                    else:
                        print("No quiz attempts yet")

                    return
            print("Student data not available")

    except FileNotFoundError:
        print("Student data file not found")