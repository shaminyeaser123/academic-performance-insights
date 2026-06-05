import os
import student_performance_analyzer as spa
try:
    while True:
        print('''
1.Add Student Mark
2.Performance Analyzer
3.Exit
''')
        inp1=input("Enter Your Choice :")
        if inp1=="1":
            obj=spa.Student()
            file_name=input("Enter File Name :")
            creation=obj.file_creation(file_name)
            if creation:
                obj.student_info()
        elif inp1=="2":
            try:
                file=input("Enter File Name :")
                if os.path.exists(file):
                    obj=spa.Performance_Analyzer(file)
                    while True:
                        print('''
    1.Highest Number in Each Subject
    2.Lowest Number in Each Subject
    3.Highest Ranking Student
    4.Lowest Ranking Student
    5.Exit''')
                        inp2=input("Enter Your Choice :")
                        if inp2=="1":
                            obj.highest_number_in_each_subject()
                        elif inp2=="2":
                            obj.lowest_number_in_each_subject()
                        elif inp2=="3":
                            obj.highest_ranking_student()
                        elif inp2=="4":
                            obj.lowest_ranking_student()
                        elif inp2=="5":
                            break
                        else:
                            print("INvalid Choice")
                else:
                    print("No file or directory")
            except Exception as e:
                print(e)
        elif inp1=="3":
            break
        else:
            print("Invalid Choice ")
except Exception as e:
    print(e)