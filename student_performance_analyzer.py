import numpy as np
import os
def check(value):
         invalid=list(filter(lambda x:x>100,value))
         if invalid:
              raise ValueError("Enter Valid Mark")
class Student:
    
    def file_creation(self,File_Name):
        isCreate=False
        self.File_Name=File_Name
        if os.path.exists(self.File_Name):
            choi=input("FILE IS ALREADY EXITS..Do you want overwrite it(y/n) :").lower()
            if choi=="y":
                os.remove(self.File_Name)
                with open(File_Name,"x") as x:
                    isCreate=True
                    pass
        else:
            with open(File_Name,"x") as x:
              isCreate=True
              pass
        return isCreate
    def student_info(self):
        li=[]
        Round=int(input("How Many Student's :"))
        if Round>0:
            for n in range(Round):
                Roll=int(input("Roll"))
                Bangla=int(input("Bangla :"))
                English=int(input("English :"))
                Math=int(input("Math :"))
                Islam_and_Moral_Education=int(input("Islam_and_Moral_Education :"))
                arr=np.array([Roll,Bangla,English,Math,Islam_and_Moral_Education])
                li.append(arr)
                check(arr)
            main_arr=np.array(li)
            np.savetxt(self.File_Name,main_arr)
        else:
                print("Please Enter a Valid Number ")
        
class Performance_Analyzer:
    def __init__(self,file):
          self.file=file
          self.subject=["Bangla","English","Math","Islam and Moral Education"]
          self.all=["Roll","Bangla","English","Math","Islam and Moral Education"]
    def highest_number_in_each_subject(self):
          arr=(np.loadtxt(self.file,ndmin=2))[0::,1::].max(axis=0)
          for m,n in zip(self.subject,arr):
               print(f"{m} : {n}")
    def lowest_number_in_each_subject(self):
          arr=(np.loadtxt(self.file,ndmin=2))[0::,1::].min(axis=0)
          for m,n in zip(self.subject,arr):
               print(f"{m} : {n}")
    def highest_ranking_student(self):
         arr=(np.loadtxt(self.file,ndmin=2))
         index=np.argmax(arr[0::,1::].mean(axis=1))
         top_student=arr[index]
         for m,n in zip(self.all,top_student):
              print(f"{m} : {n}")
    def lowest_ranking_student(self):
         arr=(np.loadtxt(self.file,ndmin=2))
         index=np.argmin(arr[0::,1::].mean(axis=1))
         lowest_student=arr[index]
         for m,n in zip(self.all,lowest_student):
              print(f"{m} : {n}")