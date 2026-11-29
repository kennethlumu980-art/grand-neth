#shuffle only works on lists
import random as rand
quiz ={
    "what is the capital city of uganda?":"Kampala",
    "I love but i donot carry?":"Father",
    "who is responsible for your future and present but has already effected the past?":"Habits",
    "2+2*2":"6",
}
items =list(quiz.items())# this creates a list for best use of  shuffle
rand.shuffle(items)
score =0 # this is to record user score
for question, answer in items:
    if(input(question + "").strip().lower()==answer.lower()):
     score+=1
print(f"Score: {score}/{len(items)}")

if score==1:
   print("too low")
elif score==2:
   print("(*..^)")
elif score==3:
   ("((^_^))")
else:
   print("(*_*)")            