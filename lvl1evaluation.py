##print('Enter a number')
##num1=int(input())
##print('Enter another number')
##num2=int(input())
##print('Put in the type of operation')
##operation=input()
##if operation=='+':
##    add=num1 + num2
##    print(add)
##elif operation=='-':
##    subtract=num1 - num2
##    print(subtract)
##elif operation=='*':
##    multiply=num1 * num2
##    print(multiply)
##elif operation=='/':
##    divide=num1 // num2
##    print(divide)

##print('enter your age.')
##age=int(input())
##print('Did you pass the DMV test?')
##question=input()
##if age>=16:
##    if question=='yes':
##        print('You can drive')
##    else:
##        print('You should take the test then')
##else:
##    years=16 - age
##    print('You cannot take the test then, it will take you',years,'years before you can take the test')
    
##for num in range(10,1,-1):
##    print(num)
##for numi in range(1,21,1):
##    print(numi)

##start=10
##start2=1
##while start >= 2:
##    print(start)
##    start=start - 1
##while start2 <= 20:
##    print(start2)
##    start2=start2 + 1

##for num in range(1,5,1):
##    for numi in range(1,5,1):
##        print('#',end='')
##    print()

##numend=4
##for num in range(1,numend+1,1):
##    for numi in range(1,numend+1,1):
##        print('*',end='')
##    numend=numend + 2
##    print()

##import random
##counter=0
##while True:
##    ran=random.randint(1,100)
##    if ran % 3==0 and ran % 2!=0:
##        counter=counter+1
##        print(ran)
##    if counter==10:
##        break

##print('enter a string')
##strr=input()
##for num in strr:
##    print(num)

##counter=0
##for num in range(1,101,1):
##    if num < 40:
##        if num % 3==0 and num % 2!=0:
##            print('multiple of 3',num)
##    elif num > 60:
##        if num % 4==0:
##            print('multiple of 4',num)
##    elif num >=40 and num <=60:
##        counter=counter + num
##print('sum',counter)
        
##while True:
##    print('Do you want to quit')
##    quitt=input()
##    if quitt=='Yes' or quitt=='yes':
##        print('See you never')
##        break
##    else:
##        print('...')

##lst=[]

##lst=['apple','banana','pineapple','ripe banana','veggies']
##print(lst[1])
##lst[1]='veggie0'
##print(lst)

##lst2=[1,2,3,4,5]
##lst2[0]=lst2[0] + 10
##print(lst2)
##lst2.insert(2,6)
##print(lst2)
##lst2.pop(2)
##print(lst2)
##lst2.append('not a number')
##print(lst2)
##lst2.remove('not a number')
##print(lst2)

##first=['Santosh','Kaavya','Sachin','Aarnav','Soham']
##last=['Shanmugam','Shanmugam2','Sawant','Forgot','Rao']
##middle=[]
##for num in range(0,len(first),1):
##    var=first[num]+last[num]
##    middle.append(var)
##print(middle)

##import random 
##lst=['BenDover','SachinSawant','AarnavForgot','SomeThing','Nameless']
##ran=random.sample(lst,2)
##ran2=''.join(ran)
##print(ran2)
##ran4=list(ran2)
##random.shuffle(ran4)
##print(ran4)
##print('Guess the first word')
##word1=input()
##print('Guess the second word')
##word2=input()
##if word1 in ran and word2 in ran:
##    print('You get 100 points')
##elif word1 in ran and word2 not in ran:
##    print('You get 50 points')
##elif word1 not in ran and word2 in ran:
##    print('You get 50 points')
##else:
##    print('You get 0 points')

##lst=['sachin','aarnav','jayden','soham','santosh']
##lstt=''.join(lst)
##print(lstt)

##lst=['dog','cat','fish','tiger','lion']
##sound=['woof','meow','silence','insert tiger sound here','insert lion sound here']
##for num in range(0,len(lst),1):
##    print(lst[num],sound[num])

##import random
##var=0
##lst=[]
##for num in range(1,11,1):
##    ran=random.randint(1,100)
##    lst.append(ran)
##for numi in lst:
##    var=var + numi
##var1= var // 10
##print(lst)
##print(var1)

##lst=[]
##for num in range(1,11,1):
##    if num % 2==0:
##        numi=num * 2
##        num=num - numi
##    lst.append(num)
##print(lst)

##import random
##lst=[]
##lst2=[]
##for num in range(1,6,1):
##    ran=random.randint(1,100)
##    lst.append(ran)
##for numi in lst:
##    numi2= numi * numi
##    lst2.append(numi2)
##print(lst)
##print(lst2)

##import random
##lst=[]
##for num in range(1,101,1):
##    ran=random.randint(1,1000)
##    lst.append(ran)
##for numi in lst:
##    if numi % 2==0:
##        print(numi)

##dictt={'tiger':5,'elephant':4,'lion':7}
##print(dictt)
##dictt['dog']=6
##print(dictt)
##print(dictt['lion'])
##print(dictt['tiger'])
##dictt['sheep']=7
##print(dictt)
##dictt['lion']=2
##print(dictt)
##dictt['elephant']=dictt['elephant'] + 4
##print(dictt)
##dictt['lion']=dictt['lion'] - 1
##print(dictt)
##dictt['cat']=8
##print(dictt)

##dictt={'Sachin':12,'My Dad':51,'John':3}
##print('Enter a new name')
##name=input()
##print('Also the age as well')
##age=int(input())
##dictt[name]=age
##print(dictt)
##print('Whose age do you wanna know?')
##agereveal=input()
##for num in dictt:
##    if agereveal==num:
##        print(dictt[num])

##dictt={'apple':1.50,'banana':2.00,'grape':2.50,'jackfruit':3.00}
##print('What fruit do you want?')
##fruits=input()
##if fruits in dictt:
##    print(fruits,dictt[fruits])
##else:
##    print('not there yet')

##dictt={'Sachin':1234567890,'Airnav':9987654329,'John':1029384756,'Timmy':6574839201,'Tommy':1234509876}
##print('Whose phone number do you want to use')
##guy=input()
##if guy in dictt:
##    print(dictt[guy])
##else:
##    print('not there, but do you want to add one in?')
##    addonein=input()
##    if addonein=='Yes':
##        print('Which person?')
##        person=input()
##        print('What is his phone number')
##        number=int(input())
##        dictt[person]=number
##        print('Succesfully added')
##        print(dictt)
##    else:
##        print('Ok, no it is')

##var=0
##dictt={'Sarah':15,'Soham':13,'Airnav':12,'Sean':100,'Marissa':70}
##for num in dictt:
##    if dictt[num] > var:
##        var=dictt[num]
##print(var)
    
##def name():
##    print('Santosh')
##name()
    
##def addition(num1,num2):
##    solution=num1 + num2
##    print(solution)
##print('Enter number 1')
##num1=int(input())
##print('Enter number 2')
##num2=int(input())
##addition(num1,num2)

##def shut_down(anything):
##    if anything=='yes':
##        return 'shutting down'
##    elif anything=='no':
##        return 'shutting aborted'
##    else:
##        return 'sure thank you'
##print('Enter anything')
##anything=input()
##print(shut_down(anything))

##def palid(word):
##    lst=list(word)
##    lst.reverse()
##    reversee=''.join(lst)
##    if word==reversee:
##        print('That is a palindrone')
##    else:
##        print('Nope')
##print('enter word')
##word=input()
##palid(word)

##var=0
##def scores(lst):
##    for num in lst:
##        global var
##        var=var + num
##    var1= var // 5
##    return var1
##lst=[100,60,78,94,85]
##print(scores(lst))

##name='Santosh'
##print(name[0])
##print(name[0:2])
##lst=list(name)
##lst.reverse()
##name1=''.join(lst)
##print(name1)
##print(name.upper())
##print(name.title())
##print(name[4:7])
##print(name.replace('a','u'))

# import random
# dictt={}
# colors=['red','blue','green','yellow','purple']
# numbers=[1,2,3,4,5]
# for num in numbers:
#     dictt[num]=random.choice(colors)
# print(dictt)






































