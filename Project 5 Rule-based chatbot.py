# Rule-based chatbot
#A chatbot that replies based on rules:
#"hello" → "Hi!"
#"your name" → "I am a bot"
#No AI, no ML
#Just logic & matching
#Python topics used:*
# * Strings
# * if-elif
# * Dictionaries
# * Loops
import json
def save(log,respond):
    try:
        with open("Chatbot log.json","w") as f:
            json.dump(log,f,indent=4)
    except Exception as e:
        with open("SystemErrors log.txt","a") as f:
            f.write("Tried to store user logs no: "+str(respond)+" but internal error occurs:\n"+str(e)+"\n")
def load():
    try:
        with open("Chatbot log.json","r") as f:
            data=json.load(f)
            return{int(k):v for k,v in data.items()}
    except FileNotFoundError:
        print("File not found! Record not loaded")
        return {}
    except Exception as e:
        with open("SystemErrors log.txt","a") as f:
            f.write("Tried to store user logs no: "+str(respond)+" but internal error occurs:\n "+str(e)+"\n")
            return {}
def table(num):
    try:
        for i in range(1,11):
            print(num,"x",i,"=",num*i)
    except Exception as e:
        with open("SystemErrors log.txt","a") as f:
            f.write("An internal error occurs while printing table:\n"+str(e)+"\n")
        print("Sorry! An error occur.")
def Add(num1,num2):
    try:
        sum=num1+num2
        return sum
    except Exception as e:
        with open("SystemErrors log.txt","a") as f:
            f.write("An internal error occurs while finding Sum:\n"+str(e)+"\n")
        print("Sorry! An error occur.")
def Diff(num1,num2):
    try:
        Dif=num1-num2
        return Dif
    except Exception as e:
        with open("SystemErrors log.txt","a") as f:
            f.write("An internal error occurs while finding difference:\n"+str(e)+"\n")
        print("Sorry! An error occur.")
def Prod(num1,num2):
    try:
        Pro=num1*num2
        return Pro
    except Exception as e:
        with open("SystemErrors log.txt","a") as f:
            f.write("An internal error occurs while finding product:\n"+str(e)+"\n")
        print("Sorry! An error occur.")
def Divi(num1,num2):
    try:
        if num2!=0:
            D=num1/num2
            return D
        else:
            print("Can't divide ",num1,"with",num2,".")
    except Exception as e:
        with open("SystemErrors log.txt","a") as f:
            f.write("An internal error occurs while dividing numbers:\n"+str(e)+"\n")
        print("Sorry! An error occur.")
def Remainder(num1,num2):
    try:
        R=num1%num2
        return R
    except Exception as e:
        with open("SystemErrors log.txt","a") as f:
            f.write("An internal error occurs while finding remainder:\n"+str(e)+"\n")
        print("Sorry! An error occur.")
def fact(num):
    factorial=1
    i=1
    while(i<=num):
        factorial=factorial*i
        i+=1
    return factorial
def sqr_root(num):
    power=float(1/2)
    num=num**power
    return num
def cube_root(num):
    power=float(1/3)
    num=num**power
    return num
def exponential(base,power):
    return base**power
def sqr(num):
    square=num**2
    return square
def cube(num):
    cub=num**3
    return cub
def Marks_Predic(marks):
    if marks<=100 and marks>=75:
        print("Bot: You passed with High marks.")
    elif marks>=50:
        print("Bot: You passed with Average marks.")
    elif marks<50 and marks>=33:
        print("Bot: You will may pass with below Average.")
    else:
        print("Bot: You will not pass!")
def check1(user):
    try:
        num=[]
        for n in user.split():
           if n.isdigit():
               num.append(int(n))
        if len(num)==0:
            print("Insufficient number! ")
            return False
        elif len(num)==1:
            print("1 number missing! ")
            return False
        else:
            return num
    except Exception as e:
        with open("SystemErrors log.txt","a") as f:
            f.write("Error occur while Analyzing text check1():\n"+str(e)+"\n")
        print("Sorry! An error occur.")
def check2(user):
    try:
        num="a"
        for n in user.split():
           if n.isdigit():
              num=int(n)
              break
        if num=="a":
            print("Insufficient number! ")
            return False
        else:
            return num
    except Exception as e:
        with open("SystemErrors log.txt","a") as f:
            f.write("Error occur while Analyzing text check2():\n"+str(e)+"\n")
        print("Sorry! An error occur.")
# def check3():
#     num=user.split()
#     n=len(num)-1
#     num2=str(num[n])
#     num1=""
#     length=len(num2)
#     for i in range(length-1):
#         num1=num1+num2[i]
Rule={
    "hi":"Hello! How are you?",
    "hello":"Hi! How are you?",
    "fine":"Glad to know that! What can I do for you?",
    "your name":"Hello! I am your Logic Bot. I can solve math problems, check pass/fail grades, and generate multiplication tables. What can I do for you?",
    "my name":"You have a nice name!",
    "how you":"I am fine. How about you!",
    "what math":"I can perform basic operations like addition, subtraction, multiplication, and division. I can also help with logic tasks like grading.",
    "why you made?":"I was developed to assist with logical and mathematical tasks.",
    "who made you":"I am developed by SRK foundations.",
    "misunderstanding?":"I'm sorry, I might have misunderstood. Please rephrase your request.",
    "bye":"Goodbye! It was a pleasure assisting you with your logic today. Have a great day!",
    "good":"Thank you very much. I am so glad to know that. If I could assist you more? ",
}
respond=0
log={}
log=load()
length=len(log)
if length==0:
    respond=0
elif length>0:
    respond=int(max(log.keys(),default=0))
print("--------------------------Rule Base Chatbot------------------------")
print("Hello! I am SRK chatbot. What can I do for you")
print("Find:\n→Add\t\t→Subtract\t\t→Product\n→Division\t→Remainder\t\t→Factorial\n→Cube\t\t→Square\t\t\t→Square Root\n→Cube Root\t\t\t→Any prediction of marks")
print("-------------------------------------------------------------------")
while(True):
    try:
        user=input("User: ")
        respond+=1   #increment with user response
        user=user.lower()
        if "hello" in user and ("how" in user and "you" in user):
            print("Bot:",Rule["hello"])
            print(Rule["how you"])
            log.update({respond:{"Chat no":respond,"user":user,"Bot":Rule["hello"]+" "+Rule["how you"]}})
            save(log,respond)
        elif "i" in user and "fine" in user:
            print("Bot:",Rule["fine"])
            log.update({respond:{"Chat no":respond,"user":user,"Bot":Rule["fine"]}})
            save(log,respond)
        elif "hi"in user:
            print("Bot:",Rule["hi"])
            log.update({respond:{"Chat no":respond,"user":user,"Bot":Rule["hi"]}})
            save(log,respond)
        elif "hello" in user:
            print("Bot:",Rule["hello"])
            log.update({respond:{"Chat no":respond,"user":user,"Bot":Rule["hello"]}})
            save(log,respond)
        elif "how" in user and "you" in user:
            print("Bot:",Rule["how you"])
            log.update({respond:{"Chat no":respond,"user":user,"Bot":Rule["how you"]}})
            save(log,respond)
        elif "your" in user and "name" in user:
            print("Bot:",Rule["your name"])
            log.update({respond:{"Chat no":respond,"user":user,"Bot":Rule["your name"]}})
            save(log,respond)
        elif "my" in user and "name" in user:
            print("Bot:",Rule["my name"])
            log.update({respond:{"Chat no":respond,"user":user,"Bot":Rule["my name"]}})
            save(log,respond)
        elif "what math" in user:
            print("Bot:",Rule["what math"])
            log.update({respond:{"Chat no":respond,"user":user,"Bot":Rule["what math"]}})
            save(log,respond)
        elif "who" in user and "made you" in user:
            print("Bot:",Rule["who made you"])
            log.update({respond:{"Chat no":respond,"user":user,"Bot":Rule["who made you"]}})
            save(log,respond)
        elif "why" in user and ("you" in user and ("made" in user or "created" in user)):
            print("Bot:",Rule["why you made?"])
            log.update({respond:{"Chat no":respond,"user":user,"Bot":Rule["why you made?"]}})
            save(log,respond)
        elif "add" in user or "sum" in user:
            nums=check1(user)
            if(nums!=False):
                 print("Bot: The sum of",nums[0],"and",nums[1],"is",Add(nums[0],nums[1]),".")
                 log.update({respond:{"Chat no":respond,"user":user,"Bot":"The sum of "+str(nums[0])+" and "+str(nums[1])+" is "+str(Add(nums[0],nums[1]))+" . "}})
                 save(log,respond)
        elif "subtract" in user or "minus" in user:
            nums=check1(user)
            if(nums!=False):
                 print("Bot: The difference of",nums[0],"and",nums[1],"is",Diff(nums[0],nums[1]),".")
                 log.update({respond:{"Chat no":respond,"user":user,"Bot":"The difference of "+str(nums[0])+" and "+str(nums[1])+" is "+str(Diff(nums[0],nums[1]))+" ."}})
                 save(log,respond)
        elif "multiply" in user or "product of" in user:
            nums=check1(user)
            if(nums!=False):
                 print("Bot: The product of",nums[0],"and",nums[1],"is",Prod(nums[0],nums[1]),".")
                 log.update({respond:{"Chat no":respond,"user":user,"Bot":"The product of "+str(nums[0])+" and "+str(nums[1])+" is "+str(Prod(nums[0],nums[1]))+" ."}})
                 save(log,respond)
        elif "divide" in user:
            nums=check1(user)
            if(nums!=False):
                 print("Bot: By dividing",nums[0],"with",nums[1],", we get",Divi(nums[0],nums[1]),".")
                 log.update({respond:{"Chat no":respond,"user":user,"Bot":"By dividing "+str(nums[0])+" with "+str(nums[1])+", we get "+str(Divi(nums[0],nums[1]))+" ."}})
                 save(log,respond)
        elif "remainder" in user:
            nums=check1(user)
            if(nums!=False):
                 print("Bot: The Remainder of",nums[0],"to",nums[1],"is",Remainder(nums[0],nums[1]),".")
                 log.update({respond:{"Chat no":respond,"user":user,"Bot":"The Remainder of "+str(nums[0])+" to "+str(nums[1])+" is "+str(Remainder(nums[0],nums[1]))+" ."}})
                 save(log,respond)
        elif "table" in user and "multiplication" in user:
            num=check2(user)
            if(num!=False):
                 print("Bot: Here is the table of",num,":")
                 table(num)
                 log.update({respond:{"Chat no":respond,"user":user,"Bot":"Table of "+str(num)+" is printed"}})
                 save(log,respond)
        elif ("welldone" in user or "good" in user) or ("nice" in user or "goodjob" in user):
            print("Bot:",Rule["good"])
            log.update({respond:{"Chat no":respond,"user":user,"Bot":Rule["good"]}})
            save(log,respond)
        elif "marks" in user and ("check" in user or "find" in user or ("predict" in user)):
            marks=check2(user)
            if(marks!=False):
                 Marks_Predic(marks)
                 log.update({respond:{"Chat no":respond,"user":user,"Bot":"Marks prediction is made"}})
                 save(log,respond)
        elif ("what" in user or "find" in user) and (("squareroot" in user or "square root" in user) and "of" in user):
            num=check2(user)
            if(num!=False):
                 print("Bot: Square root of",num,"is",sqr_root(num),".")
                 log.update({respond:{"Chat no":respond,"user":user,"Bot":"Square root of "+str(num)+" is "+str(sqr_root(num))+" ."}})
                 save(log,respond)
        elif ("what" in user or "find" in user) and (("cuberoot" in user or "cube root" in user) and "of" in user):
            num=check2(user)
            if(num!=False):
                 print("Bot: Cube root of",num,"is",cube_root(num),".")
                 log.update({respond:{"Chat no":respond,"user":user,"Bot":"Cube root of "+str(num)+" is "+str(cube_root(num))+" ."}})
                 save(log,respond)
        elif ("what" in user or "find" in user) and ("square" in user and "of" in user):
            num=check2(user)
            if(num!=False):
                 print("Bot: Square of",num,"is",sqr(num),".")
                 log.update({respond:{"Chat no":respond,"user":user,"Bot":"Square of "+str(num)+" is "+str(sqr(num))+" ."}})
                 save(log,respond)
        elif ("what" in user or "find" in user) and ("cube" in user and "of" in user):
            num=check2(user)
            if(num!=False):
                 print("Bot: Cube of",num,"is",cube(num),".")
                 log.update({respond:{"Chat no":respond,"user":user,"Bot":"Cube of "+str(num)+" is "+str(cube(num))+" ."}})
                 save(log,respond)
        elif ("what" in user or "find" in user) and ("factorial" in user and "of" in user):
            num=check2(user)
            if(num!=False):
                 print("Bot: Factorial of",num,"is",fact(num),".")
                 log.update({respond:{"Chat no":respond,"user":user,"Bot":"Factorial of "+str(num)+" is "+str(fact(num))+" ."}})
                 save(log,respond)
        elif ("what" in user or "find" in user) and ("exponent" in user and "base" in user):
            nums=check1(user)
            if(nums!=False):
               print("Bot:",nums[0],"power",nums[1],"is equal to",exponential(nums[0],nums[1]),".")
               log.update({respond:{"Chat no":respond,"user":user,"Bot":str(nums[0])+" power "+str(nums[1])+" is equal to "+str(exponential(nums[0],nums[1]))+" ."}})
               save(log,respond)
        elif "bye" in user or "good bye" in user:
            print("Bot:",Rule["bye"])
            log.update({respond:{"Chat no":respond,"user":user,"Bot":Rule["bye"]}})
            save(log,respond)
            break
        else:
            print("Bot:",Rule["misunderstanding?"])
            log.update({respond:{"Chat no":respond,"user":user,"Bot":Rule["misunderstanding?"]}})
            save(log,respond)
    except Exception as e:
        with open("SystemErrors log.txt","a") as f:
            f.write("Operational error occurs interally at "+str(respond)+"\n "+str(e)+"\n")
        print("Sorry there is a problem!")