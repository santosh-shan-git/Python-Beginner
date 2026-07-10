##strr='The fox waS Hungry so he wEnt ON a HUNt'
##titledv=strr.title()
##print(strr.title())
##lst=titledv.split(' ')
##print(lst)

####vowel=0
##dictt={}
##print('Enter a word')
##word=input()
##for num in word:
##    if 'a'==num:
##        if 'a' in dictt:
##            dictt['a']=dictt['a'] + 1
##        elif 'a' not in dictt:
##            dictt['a']=1
##
##    if 'e'==num:
##        if 'e' in dictt:
##            dictt['e']=dictt['e'] + 1
##        elif 'e' not in dictt:
##            dictt['e']=1
##
##    if 'i'==num:
##        if 'i' in dictt:
##            dictt['i']=dictt['i'] + 1
##        elif 'i' not in dictt:
##            dictt['i']=1
##
##    if 'o'==num:
##        if 'o' in dictt:
##            dictt['o']=dictt['o'] + 1
##        elif 'o' not in dictt:
##            dictt['o']=1
##    if 'u'==num:
##        if 'u' in dictt:
##            dictt['u']=dictt['u'] + 1
##        elif 'u' not in dictt:
##            dictt['u']=1
####print('There are',vowel,'vowels in',word)
##print(dictt)

##lst=[]
##print('Enter your full name')
##fn=input()
##upperfn=fn.upper()
##for num in upperfn:
##    if num not in lst:
##        lst.append(num)
##lst.sort()
##print(lst)

##print('Enter first and last')
##fn=input()
##f,n=fn.split(' ')
##ff=f[0]
##user=ff + n
##print(user.lower())

##print('enter a string of numbers seperated by spaces')
##numstr=input()
##numstr=numstr.split(' ')
##for num in numstr:
##    if int(num) % 2==0:
##        print(num)

##lst=[]
##vowel=['a','e','i','o','u']
##def lstfunc(word):
##    for num in word:
##        if num not in vowel:
##            lst.append(num)
##    print(lst)
##print('Enter in a word')
##word=input()
##lstfunc(word)

##var=0
##var2=0
##var3=0
##var4=0
##var5=0
##var6=0
##varr=0
##varr1=0
##sub = ['math','science','ela','history','enrichment']
##dictt={'John':[65,90,67,78,95],'Anna':[90,34,100,89,87],'Adam':[58,34,67,12,78],'Bud':[45,10,84,89,99],'Joseph':[91,93,95,86,100]}
##
##for num in dictt['John']:
##    var=var + num
##    var2=var // 5
##print(var2)
##var=0
##for numi in dictt['Anna']:
##    var=var + numi
##    var3=var // 5
##print(var3)
##var=0
##for numi1 in dictt['Adam']:
##    var=var + numi1
##    var4=var // 5
##print(var4)
##var=0
##for numi2 in dictt['Bud']:
##    var=var + numi2
##    var5=var // 5
##print(var5)
##var=0
##for numi3 in dictt['Joseph']:
##    var=var + numi3
##    var6=var // 5
##print(var6)
##var=0
##
##for numii in dictt:
##    varr=varr + dictt[numii][0]
##    varr1=varr // 5
##print('Math average=',varr1)
##varr=0
##varr1=0
##for numii1 in dictt:
##    varr=varr + dictt[numii1][1]
##    varr1=varr // 5
##print('Science average=',varr1)
##varr=0
##varr1=0
##for numii2 in dictt:
##    varr=varr + dictt[numii2][2]
##    varr1=varr // 5
##print('Ela average=',varr1)
##varr=0
##varr1=0
##for numii3 in dictt:
##    varr=varr + dictt[numii3][3]
##    varr1=varr // 5
##print('History average=',varr1)
##varr=0
##varr1=0
##for numii4 in dictt:
##    varr=varr + dictt[numii4][4]
##    varr1=varr // 5
##print('Science average=',varr1)
##varr=0
##varr1=0
##
##print('what new subject name?')
##subname=input()
##sub.append(subname)
##for somethin in dictt:
##    print('put the',subname,'score for',somethin)
##    score=int(input())
##    dictt[somethin].append(score)
##print(dictt)

##dictt={}
##lst=[]
##print('How many words do you want to enter?')
##enter=int(input())
##for num in range(1,enter+1,1):
##    print('Alright enter your words')
##    words=input()
##    lst.append(words)
##    print(lst)
##for nume in lst:
##    for ch in nume:
##        if ch not in dictt:
##            dictt[ch]=1
##        else:
##            dictt[ch]= dictt[ch] + 1
##
##print(dictt)

##import random
##dictt={}
##lst=[]
##for num in range(1,6,1):
##    ran=random.randint(1,50)
##    ransquare=ran * ran
##    dictt[ran]=ransquare
##for numi in dictt:
##    lst.append(dictt[numi])
##    lst.sort()
##print(dictt)
##print(lst[0],'Minimum')
##print(lst[-1],'Maximum')

##def shopping(name,price,discount):
##    final=price-discount
##    return final
##print('What is the name of the item')
##name=input()
##print('What is the price')
##price=float(input())
##print('What is discount')
##discount=int(input())
##print('Final prices',shopping(name,price,discount))

##lst=[]
##def sentence(sen):
##    word=1
##    for numii in sen:
##        if ' ' in numii:
##            word=word + 1
##    print(word)
##    global lst
##    lst.append(word)
##
##    
##for num in range(1,6,1):
##    print('Enter a sentence')
##    sen=input()
##    sentence(sen)
##lst.sort()
##print(lst)
##print('Max',lst[-1])

##dictt={}
##print('Enter sentence')
##sen=input()
##for numii in sen:
##    o=ord(numii)
##    dictt[numii]=o
##print(dictt)

##def function(intt,lst):
##    if type(intt)==int:
##        print(lst[intt:-1])
##    else:
##        print(lst)
##lst=[1,2,3,4,5,6,7,8,9,0]
##print('enter integer')
##intt=int(input())
##function(intt,lst)

##lst=[]
##def function(n):
##    for num in range(1,n+1,1):
##        if num % 2==0:
##            lst.append(num)
##    return lst
##print('enter number')
##n=int(input())
##print('even numbers',function(n))


##def counterr():
##    counter=0
##    while True:
##        print('Do you wanna increase count?')
##        count=input()
##        if count=='Yes' or count=='yes':
##            print('ok')
##            counter=counter+1
##        else:
##            print('Ok')
##            print('you have said yes',counter,'times')
##            break
##counterr()

##lst2=[]
##counter=0
##print('enter full name')
##fn=input()
##fnupper=fn.upper()
##lst=list(fnupper)
##for num in lst:
##    if num not in lst2:
##        lst2.append(num)
##full=' '.join(lst2)
##print(full)

##strr='   FredFlintstone   '
##print(len(strr))
##print(strr)
##strrr=strr.strip()
##print(len(strrr))
##print(strr)

##print('enter full name')
##fn=input()
##f,n=fn.split(' ')
##fpass=f[0]
##print(fpass.lower()+n.lower())


##print('enter str')
##string=input()
##for num in string:
##    print(ord(num))

##for num in range(33,257,1):
##    print(chr(num))

##lst=['basketball','football','volleyball','tennis','badminton']
##joined='**'.join(lst)
##print(joined)
##print(joined[-3])
##print(joined[5:19])
##print(ord(joined[16]))
##print(joined[20].isalpha())

# print('Enter name')
# name=input()
# print('Enter birthdate')
# bday=input()
# print('Enter city you live in')
# city=input()

# bdaylst=bday.split('/')
# bdaypass=''.join(bdaylst)

# nameslice=name[0:4]
# namepass=nameslice.upper()

# cityslice=city[0:3]
# citypass=cityslice.upper()

# password=namepass + bdaypass + citypass
# print(password)

##counter=1
##import time
##var=open('mmm.txt','r')
##for num in var:
##    time.sleep(1)
##    print(counter,num.strip('\n'))
##    counter=counter+1
##var.close()

##counter=0
##import random
##var=open('starr.txt','w')
##for num in range(1,1001,1):
##    ran=random.randint(1,10000)
##    var.write(str(ran)+'\n')
##var=open('starr.txt','r')
##for numi in var:
##    numi=numi.strip('\n')
##    print(numi)
##    counter=counter + int(numi)
##print(counter)
##var.close()

##counter=0
##var=open('star.txt','r')
##varr=open('answer2.txt','r')
##for num in var:
##    num=num.strip('\n')
##    print(num)
##    answerguess=input()
##    for numi in varr:
##        numi=numi.strip('\n')
##        if answerguess==numi:
##            print('correct')
##            counter=counter+1
##            break
##        else:
##            print('Incorrect')
##            print(numi)
##            break
##print('Your score is',counter,'out of 5!')
##var.close()


##var=open('actual.txt','r')
##for num in var:
##    print(num.strip('\n'))
##var.close()

##volume=0
##def cube(l,w,h):
##    volume=l * w * h
##    print(volume)
##print('Enter length')
##l=int(input())
##print('Enter width')
##w=int(input())
##print('Enter height')
##h=int(input())
##cube(l,w,h)

##c=0
##def counter():
##    global c
##    print('Do you want to increase counter?')
##    a=input()
##    if a=='yes':
##        c=c+1
##    elif a=='no':
##        pass
##    else:
##        print('Invalid')
##    print('You said yes',c,'number of times')
##while True:
##    counter()         
    
##diction={}
##def skool(n,s):
##    global diction
##    diction[n]=s
##    print(diction)
##while True:
##    print('Enter student name')
##    n=input()
##    print('Enter student score')
##    s=input()
##    skool(n,s)


##def function():
##    print('Enter your age.')
##    age=int(input())
##    years=20 - age
##    answer=2022 + years
##    print('You will be 20 in',answer,'and it will take you',years,'years')
##function()


##dictt={'Jaws':['i forgot'],'Sonic The Hedgehog 2':['Sonic','Tails','Dr. Eggman','Knuckles','etc.'],'Minions:Rise Of Gru':['Gru','Minions']}
##def function(moviename):
##    for num in dictt:
##        if moviename==num:
##            print(dictt[num])
##print('Movie Name here')
##moviename=input()
##function(moviename)

##def function(strr):
##    for num in strr:
##        print(ord(num),num)
##print('Give word')
##strr=input()
##function(strr)


##import random
##def num(num1##=1,num2##=10):
##    
####print('Enter number')
####num1=input()
####print('Enter another number bigger than first number')
####num2=input()
##num()

##def function(name,greeting='Howdy'):
##    print(name)
##    print(greeting)
##print('name pls')
##name=input()
##print('greeting pls and dont have to say anything, just press enter')
##greeting=input()
##if greeting=='':
##    function(name)
##else:
##    function(name,greeting)

##def function(num):
##    numsquare=num * num
##    return numsquare
##print('enter number')
##num=int(input())
##print(function(num))

##dictt={}
##counter=0
##print('Enter full name')
##fn=input()
##fnupper=fn.upper()
##lst=list(fnupper)
##lst.sort()
##joined=''.join(lst)
##for num in joined:
##    dictt[num]=''
##for numi in dictt:
##    print(numi,end=' ')

##counterh=0
##counterl=0    
##print('Enter str')
##sentenceword=input()
##for num in sentenceword:
##    if num.isupper()==True:
##        counterh=counterh+1
##    if num.islower()==True:
##        counterl=counterl+1
##print('Upper',counterh)
##print('Lower',counterl)

##lst=[]
##for i in range(1,11,1):
##    print('enter name')
##    name=input()
##    if name[-1]=='a' or name[-1]=='A':
##        lst.append(name)
##print(lst)

####lst=[]
####lst1=[]
##place='California'
####name='Santosh'
####print('a:',place[-1])
####print('b:',place[-2]+place[-1])
####print('c:',place[::-1])
####print('d:',place.upper())
####lst=list(place)
####lst.pop(1)
####lst.insert(1,'i')
####place1=''.join(lst)
####print('e:',place1)
####lst1=list(name)
####name1=' '.join(lst1)
####for num in name1:
####    print(num)
##place[1]=place[3]
##print(place)

##lst=[]
##print('enter your name')
##name=input()
##print("One friend's name.")
##friendname=input()
##for l in name:
##    if l in friendname:
##        if l not in lst:
##            lst.append(l)
##print('common letters',lst)

##def squares():
##    for num in range(1,101,1):
##        numi=num * num
##        print(str(num).ljust(2),'|',str(numi).rjust(2))
##        print()
##squares()

##counter=0
##upper=0
##lower=0
##print('create a password')
##password=input()
##if len(password)<=8:
##    print('not valid, should be at least 8 characters long')
##for num in password:
##    if num.isdigit()==True:
##        counter=counter+1
##    if num.isupper()==True:
##        upper=upper+1
##    if num.islower()==True:
##        lower=lower+1
##if counter <=0:
##    print('invalid, must contain atleast one number')
##if upper <=0:
##    print('invalid, must contain atleast one uppercase letter')
##if lower <=0:
##    print('invalid, must contain atleast one lowercase letter')
##if counter >=0 and upper >=0 and lower >=0 and len(password) >=8:
##    print('Password Accepted!')

##dictt={}
##print('make sentence')
##sentence=input()
##for num in sentence:
##    dictt[num]=ord(num)
##print(dictt)
    
##def animals(wild,domestic):
##    print('enter in an animal.')
##    a=input()
##    if a in wild:
##        print(a,'is a wild animal')
##    elif a in domestic:
##        print(a,'is a domestic animal')
##    else:
##        print('This is not an animal we have')
##wild=('lion','tiger','snake','scorpion','zebra')
##domestic=('dog','cat','fish','hamster','mouse')
##animals(wild,domestic)

##lst=[]
##import random
##def numbers(lst):
##    print('do you want to print negative numbers or positive numbers?')
##    a=input()
##    for o in lst:
##        if a=='negative' or a=='Negative':
##            if o < 0:
##                print(o)
##        elif a=='positive' or a=='Positive':
##            if o > 0:
##                print(o)
##        else:
##            print(0)
##for n in range(1,21,1):
##    ran=random.randint(-255,255)
##    lst.append(ran)
##numbers(lst)


##def total(p,t):
##    at=t / 100
##    at2=p * at
##    price=p + at2
##    return price
##print('price?')
##p=float(input())
##print('tax percentage(dont add the percentage sign)')
##t=int(input())
##print(total(p,t))

##def gloabl():
##    global a
##    a=a+5
##    print(a)
##a=5
##print(a)
##gloabl()
##gloabl()
##gloabl()

##from area_functions import *
##        
##print('what shape do you want to find its area of?')
##shape=input()
##
##if shape=='Circle' or shape=='circle':
##    circle(shape)
##if shape=='Rectangle' or shape=='rectangle':
##    rectangle(shape)
##if shape=='Triangle' or shape=='triangle':
##    triangle(shape)

##lst2=[]
##print('enter full name')
##fn=input()
##fnup=fn.upper()
##for letter in fnup:
##    if letter not in lst2:
##        lst2.append(letter)
##lst2.sort()
##strr=''.join(lst2)
##print(strr)

##print('enter a str of numbers seperated by spaces.')
##even=input()
##nospace=even.split(' ')
##for num in nospace:
##    if int(num) % 2==0:
##        print(int(num))

##lst=['basketball','football','volleyball','tennis','badminton']
##strr='**'.join(lst)
##print(strr)
##print(strr[-3])
##print(strr[5:19])
##print(ord(strr[14]))
##print(strr.isalpha())

##print('enter name')
##name=input()
##print('enter date of birth')
##birth=input()
##print('enter city you live in')
##city=input()
##nameup=name.upper()
##namepass=nameup[0:4]
##birthpas=birth.split('/')
##birthpasjoin=''.join(birthpas)
##birthpass=birthpasjoin[0:4]
##cityup=city.upper()
##citypass=cityup[0:3]
##password=namepass + birthpass + citypass
##print(password)

##months='JanFebMarAprMayJunJulAugSepOctNovDec'
##sep=months[24:27]
##start=(10-1)*3
##end=start + 3
##print(sep[start:end])

# zoo={'elephants':'','lions':'','penguins':'','dolphins':'','gorillas':'','monkeys':''}
# for key in zoo:
#     print('How many',key,'entered the zoo?')
#     value=int(input())
#     zoo[key]=value
#     print(zoo)

# parts={'monitor':{'Acer':100},'pc':{'Dell':1000},'mouse':{'Piktech':25},'keyboard':{'Razer':50}}
# for part in parts:
#     print(part)
#     for brand in parts[part]:
#         print(parts[part][brand])

# scores={'English':85,'Math':98,'Science':94,'History':91,'World Language':99}
# add={'English':85,'Math':98,'Science':94,'History':91,'World Language':99}
# for k in add:
#     add[k]=add[k]+10
# # print(scores)
# # print(add)
# mt={'Mid-Term':scores,'Term':add}
# for kk in mt:
#     print(kk)
#     for subject in mt[kk]:
#         print(subject,mt[kk][subject])

# counter=0
# bike={'make':'ducati', 'model':['panigale v2', 'panigale v4', 'panigale spl edition'], 'engine':[675, 765, 850, 1000], 'color':['red', 'black', 'green', 'blue', 'white']}
# for make in bike:
#     counter=counter+1
#     print('choose one:',bike[make])
#     i=input()
#     print(counter)
#     if counter==2:
#         if i=='panigale v2':
#             print('ok, v2')
#         if i=='panigale v4':
#             print('ok, v4')
#         if i=='panigale spl edition':
#             print('ok, spl edition')
#         else:
#             print('not in the list')
        
# import random
# lst=[]
# for num in range(1,11,1):
#     ran=random.randint(1,20)
#     lst.append(ran)
# lst.sort()
# lst.reverse()
# print(lst)
# for v in lst:
#     if v > 10:
#         print(v,'>10')

#Given a list of integers, sort it in such a way that elements with the highest occurrence should come first. If two elements have the same occurrence, keep the lower number before.
# dictt={}
# lst=[]
# counter=1
# for v in range(1,11,1):
#     print('list a number')
#     nums=int(input())
#     lst.append(nums)
# for v2 in lst:
#     if v2 not in dictt:
#         dictt[v2]=counter
#         # print('put in dict',dictt[v2])
#     else:
#         # print(dictt[v2])
#         dictt[v2]=dictt[v2]+1
# lst2=list(dictt.keys())



#Ask 5 people to enter their name and favorite food. Add all the names to a list and their favorite food to another list. Print the name and their favorite food next to each other.
# lst=[]
# lst2=[]
# for v in range(1,3,1):
#     print('what is your name')
#     name=input()
#     print('what is your fav food')
#     food=input()
#     lst2.append(food)
#     lst.append(name)

# for v in range(0,2,1):
#     print(lst[v],lst2[v])

# shapes={'square':4, 'circle':0, 'hexagon':6, 'decagon':10}
# print('what is your favorite shape?')
# inp=input()
# if inp in shapes:
#         print(inp, shapes[inp])
# elif inp not in shapes:
#     print('we do not have it, what is the # of sides?')
#     sides=int(input())
#     shapes[inp]=sides
#     print(shapes)

# countries={'USA':'Washington DC','India':'New Delhi','Canada':'Ottawa'}
# print('enter the country you live in')
# country=input()
# if country in countries:
#     print(countries[country])
# else:
#     print('We do not have that country, we will add it into our roster')
#     print('enter the capital city of that country')
#     newcapital=input()
#     countries[country]=newcapital
#     print(countries)
        
# vehicle={'brand':'', 'model':'', 'make year':'', '# of seats':'', 'color of car':''}
# print('brand of vehicle?')
# b=input()
# print('model?')
# mo=input()
# print('make year')
# ma=int(input())
# print('# of seats')
# num=int(input())
# print('car color?')
# c=input()

# vehicle['brand']=b
# vehicle['model']=mo
# vehicle['make year']=ma
# vehicle['# of seats']=num
# vehicle['color of car']=c

# print(vehicle)

# del vehicle['# of seats']

# print('engine size?')
# e=int(input())
# vehicle['engine size']=e

# print(vehicle)

# import random
# fre={}
# lst=['a','a','c','b','e','b','d','s','s','z','p','s','p','m','s','o']
# ran=random.sample(lst, 3)
# print(ran)
# def findcount(let):
#     count=0
#     for i in lst:
#         if let==i:
#             count=count + 1
#     print(count,'is the counter')
#     return count


# for v in ran:
#     val = findcount(v)
#     fre[v]=val

# print(fre)

Topper= { 'Grade 3': 'John Peters', 'Grade4': 'Varun Kumar', 'Grade5': 'Michael Chan', 'Grade 6' : 'Luke' }
print(Topper)
print('who is the current topper of grade 3?')
three=input()
Topper['Grade 3']=three
print(Topper)

print("what is Luke's last name?")
six=input()
Topper['Grade 6']='Luke '+ six
print(Topper)

print("what is Grade 7 Topper's name?")
seven=input()
Topper['Grade 7']=seven
print(Topper)


            
    
    












































    












































