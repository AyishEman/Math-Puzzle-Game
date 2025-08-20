import random
import calculator
print("Math Puzzle Challenge")
print("you will be asked 5 questions; if u stucked u can use calculator")

def create_quest():
    operator=["+","-","*","/","**"]
    num1=random.randint(1,20)
    num2=random.randint(1,20)
    operation=random.choice(operator)
    quest= f"{num1} {operation} {num2}"
    answer= eval(quest)
    return quest,answer
def ask_quest(quest,answer):
    try:
       print(f"quiz: {quest} ?")
       while True:
          use_cal=input("U need calculator? [y/n]").lower()
          if use_cal in ['y','n']:
              break
          else:
              print("please only enter 'y' or 'n'")
       if use_cal== "y":
           calculator.calculator()
       user_ans=input("solve the quiz:")
       if round(float(user_ans),3)==round(answer,3):
           print("good job")
           return True
       else:
           print(f"wrong❌ \ncorrect answer was {answer}")
           return False
    except ValueError:
        print("you didn't enter number")
        return False
def start_challenge():
    score=0
    total_question=5
    for i in range(total_question):
        quest,answer=create_quest()
        if ask_quest(quest,answer):
            score+=1
    print(f"Game over🏁 \nYou got scores:{score}")

if __name__=="__main__":
    start_challenge()





