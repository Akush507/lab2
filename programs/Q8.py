# Write a program to input two sets of student roll numbers: one who play cricket and
# another who play football. Find:
# a. Students who play both sports
# b. Students who play only one sport
# c. Students who play neither (given a master list of all students)

students = set(map(int , input('enter roll no of all the students: ').split()))
cricket = set(map(int , input('enter rollno of student who plays cricket: ').split()))
football = set(map(int , input('enter rollno of student who plays football: ').split()))
players = cricket|football

print(f"{type(cricket)}   {cricket}")
print(f"{type(football)}   {football}")

both = cricket & football
print(f'student who play both cricket and football are: {both}')

only_football = football - cricket
print(f'student who play football only are: {only_football}')

only_cricket = cricket - football
print(f'student who play cricket only are: {only_cricket}')

print(f"student who play neither sports are: {students - players}")
