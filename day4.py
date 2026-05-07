
def student_result( name , python_marks, computer_marks , english_marks):
 

 total_marks = python_marks + computer_marks + english_marks
 avg_marks = total_marks /3

 if avg_marks >= 80:
         print("excellent")
 elif avg_marks >= 50:
         print( "pass")   
 elif avg_marks <= 50:
         print("fail")

 print("\n___________student result card ___________")

 print(f"name:", {name})
 print(f"total_marks" , {total_marks})
 print(f"avg_marks" , {avg_marks})

 name = input("enter your name")
 python_marks = int(input(" enter your python marks"))
 computer_marks = int(input("enter your computr marks"))
 english_marks = int(input(" enter your english marks"))

