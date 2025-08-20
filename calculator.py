# calculator
def calculator():
  try:
      num1=float(input("enter num 1 :"))
      num2=float(input("enter num 2 :"))
      operator=input("operations : + - * / // %  ** :")

      if operator=="+":
       print("sum = ",num1,"+",num2,"=",num1+num2)
      elif operator=="-":
       print("subtracted = ",num1,"-",num2,"=",num1-num2)
      elif operator=="*":
       print("multiplied = ",num1,"X",num2,"=",num1*num2)
      elif operator=="/":
         if num2 != 0:
          print("divided = ",num1,"/",num2,"=",num1/num2)
         else:
           print("can't divide by zero")
      elif operator=="//":
       print("floor division = ",num1,"//",num2,"=",num1//num2)
      elif operator=="%":
       print("remainder = ",num1,"%",num2,"=",num1%num2)
      elif operator=="**":
       print("exponent = ",num1,"^",num2,"=",num1**num2)
      else:
       print("U did't choose valid operator")
  except ValueError:
    print("please choose a valid number")

  if __name__=="__main__":
    print("welcome to math world")
    calculator()
