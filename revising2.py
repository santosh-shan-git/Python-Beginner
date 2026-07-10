##points=0
##for num in range(1,4,1):
##    print('Enter fictional character name.')
##    name=input()
##    counter=0
##    if 'a' in name:
##        counter=counter+1
##    if 'e' in name:
##        counter=counter+1
##    if 'i' in name:
##        counter=counter+1
##    if 'o' in name:
##        counter=counter+1
##    if 'u' in name:
##        counter=counter+1
##    
##    if counter==0:
##        print('You get 20 points')
##        points=points+20
##    
##    elif counter==2:
##        print('You get 100 points')
##        points=points+100
##
##    elif counter==1 or counter >2:
##        print('You get 75 points')
##        points=points+75
##print('You got',points,'points total')

##lst=[]
##print('How many words do you want to enter?')
##enter=int(input())
##for num in range(1,enter+1,1):
##    print('Enter words')
##    words=input()
##    lst.append(words)
##lst.sort()
##for numi in lst:
##    if 'a' in numi:
##        print(numi)

##lst=['Basketball','Soccer','Badminton','Baseball','Volleyball']
##print('I am gonna show this:',lst)
##print(lst[2:5])
##
##
##print('Which sport do you want to remove?')
##removed=input()
##print('Which sport would you replace it with?')
##replace=input()
##indexs=lst.index(removed)
##lst[indexs]=replace
##print(lst)
##
##lst.sort(reverse=1)
##print(lst)

##import random
##lst=['Word','Sentence','Something','Eon','Sonic']
##ran=random.choice(lst)
##ran2=list(ran)
##random.shuffle(ran2)
##ran2j=''.join(ran2)
##print(ran2j)
##print('Guess the word')
##guess=input()
##if guess==ran:
##    print('Correct')
##elif guess!=ran:
##    print('Wrong')
##    print('here is the answer:',ran)
##else:
##    print('????')

##def strings(str1,str2):
##    if len(str1)==len(str2):
##        return 1
##    else:
##        return 0
##print('Enter a string')
##str1=input()
##print('Enter second string')
##str2=input()
##print(strings(str1,str2))

##print('Enter a string')
##strr=input()
##for num in range(0,len(strr),1):
##    if num %2 != 0:
##        print(strr[num])

##print('enter sentence')
##sentence=input()
##lst=sentence.split(' ')
##for num in range(0,len(lst),1):
##    if lst[num].startswith('t'):
##        print(lst[num])

##import random
##lst=[]
##lst2=[]
##counterup=0
##counterlo=0
##for num in range(65,91,1):
##    lst.append(chr(num))
##for numi in range(97,123,1):
##    lst.append(chr(numi))
##for nume in range(1,11,1):
##    ran=random.choice(lst)
##    lst2.append(ran)
##ran2=''.join(lst2)
##for var in ran2:
##    if var.isupper()==True:
##        counterup=counterup+1
##    elif var.islower()==True:
##        counterlo=counterlo+1
##print(ran2)
##print(counterup)
##print(counterlo)

lst=[]
import random
for num in range(1,11,1):
   ran=random.randint(1,50)
   lst.append(ran)
print(lst)

shopping={'Jeans':2,'shoe':1,'shirt':2,'t-shirt':3,'belt':2}
print(shopping)
while True:
   print('Do you want anything else to be added?')
   answer=input()
   if answer=='No':
       print('ok, no it is')
       break
   elif answer=='Yes':
           print('what do you want to add')
           add=input()
           print('How much of that do you want?')
           want=int(input())
           for num in shopping:
               if add in num:
                   print('It is already there. Do you want to increase the quantity of it?')
                   question=input()
                   if question=='Yes':
                       print('How much more do you want to add?')
                       add2=int(input())
                       add3=shopping[num] + add2
                       shopping[num]=add3
                       print(shopping)
                       break
   if add not in num:
       shopping[add]=want
       print(shopping)
            
            

            
                















    
        








































