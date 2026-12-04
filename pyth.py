name=input("Enter your name")
stream=input("SEnter your stream:")

sub1 = float(input("Subject 1: "))
sub2 = float(input("Subject 2: "))
sub3 = float(input("Subject 3: "))
sub4 = float(input("Subject 4: "))
sub5 = float(input("Subject 5: "))
print("\nEnter marks out of 100:")

total=sub1+sub2+sub3+sub4+sub5
percentage=total/500*100

if percentage>=90:
    print("Grade A+")
elif percentage>=80:
    print("Grade A")
elif percentage>=70:
    print("Grade B")
elif percentage>60:
    print("Grade C")
elif percentage>=50:
    print("Grade D")
elif percentage>=35:
    print("Pass")
else:
    print("Fail") 

# Marksheet Display

print("\n")
print("======================================")
print("             STUDENT MARKSHEET")
print("======================================")

print("Student Name :", name)
print("Stream       :", stream)

print("--------------------------------------")
print("Subject Name          Marks")
print("--------------------------------------")

print("Subject 1             ", sub1)
print("Subject 2             ", sub2)
print("Subject 3             ", sub3)
print("Subject 4             ", sub4)
print("Subject 5             ", sub5)

print("--------------------------------------")
print("Total Marks :", total, "/ 500")
print("Percentage  :", round(percentage, 2), "%")

print("======================================")
print("          END OF MARKSHEET")
print("======================================")
