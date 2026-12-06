gryffindor = 0
ravenclaw = 0
hufflepuff = 0
slytherine = 0
#question 1
print("Q1) Do you like dawn or dusk?")
print("       1) dawn")
print("       2) dusk")
answer = int(input("Enter your answer 1-2"))
if answer == 1:
  gryffindor += 1
  ravenclaw +=1
elif answer == 2:
  hufflepuff +=1
  slytherine +=1
else:
  print("wrong input!")
#question 2
print("Q2) When Iam de@d , I want people to remember me as:")
print("          1)The good")
print("          2)The great")
print("          3)The wise")
print("          4)The bold")
answer= int(input("Enter your answer 1-4"))
if answer == 1:
  hufflepuff += 2
elif answer == 2:
  slytherine +=2
elif answer == 3:
  ravenclaw += 2
elif answer == 4:
  gryffindor += 2
else:
  print("wrong input!")
#question 3
print("Q) Which kind of instrument most please your ear?")
print("       1)The voilin")
print("       2)The trumpet")
print("       3)The piano")
print("       4)The drum")
answer=int(input("Enter your answer 1-4"))
if answer == 1:
  slytherine += 4
elif answer == 2:
  hufflepuff += 4
elif answer == 3:
  ravenclaw += 4
elif answer == 4:
  gryffindor += 4
else:
  print("wrong input!")
print("SCORES:")
print("gryffindor:",gryffindor)
print("slytherine:",slytherine)
print("hufflepuff:",hufflepuff)
print("ravenclaw:",ravenclaw)
highest_score = max(gryffindor, ravenclaw, hufflepuff, slytherine)

print("House(s) with the most points:")
if gryffindor == highest_score:
    print("Gryffindor")
if ravenclaw == highest_score:
    print("Ravenclaw")
if hufflepuff == highest_score:
    print("Hufflepuff")
if slytherine == highest_score:
    print("Slytherin")
