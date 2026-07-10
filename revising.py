##import random
##som=0
##half=0
##product=1
##eh=open('ehh.txt','w')
##for num in range(1,11,1):
##    ran=random.randint(1,50)
##    eh.write(str(ran)+'\n')
##eh=open('ehh.txt','r')
##for numi in eh:
##    numi=numi.strip('\n')
##    if half < 5:
##        som=som + int(numi)
##    elif half >= 5:
##        product=product * int(numi)
##    half=half + 1
##print('sum',som)
##print('product',product)
##eh.close()

##fullname=0
##linecounter=0
##names=open('names.txt','r')
##for numi in names:
##    linecounter=linecounter + 1
##    if linecounter % 2==0:
##        fullname=fullname + 1
##print(fullname)
####names=open('names.txt','w')
####names.write('Joe\n'+'Mama\n'+'Quandale\n'+'Dingle\n'+'Santosh\n'+'Shanmugam\n'+'Kaavya\n'+'Shanmugam\n'+'The\n'+'Rock\n')
####names.close()
####for num in names:
####    num=num.strip('\n')
####    print(num)

##lst=['+','-','/','*']
##counter=0
##test=1
##import random
##for test in range(1,11,1):
##    ran=random.randint(1,50)
##    ran2=random.choice(lst)
##    ran3=random.randint(1,50)
##    questions=str(ran) + ran2 + str(ran3)
##    print('Note that division still has a few kinks')
##    print(questions)
##    guess=float(input())
##    if '+' ==ran2:
##        answerplus=ran + ran3
##        if guess==answerplus:
##            print('Correct')
##            counter=counter + 1
##        else:
##            print('Wrong')
##    elif '-'==ran2:
##        answerminus=ran - ran3
##        if guess==answerminus:
##            print('Correct')
##            counter=counter + 1
##        else:
##            print('Wrong')
##    elif '*'==ran2:
##        answer=ran * ran3
##        if guess==answer:
##            print('Correct')
##            counter=counter + 1
##        else:
##            print('Wrong')
##    elif '/'==ran2:
##        answerdivide=ran / ran3
##        if guess==answerdivide:
##            print('Correct')
##            counter=counter + 1
##        else:
##            print('Wrong')
##print('The score is',counter,'out of 10')

##var=7
##for num in range(1,6,1):
##    for numi in range(1,num +1,1):
##        print(var,end=' ')
##    print()
##    var=var + 1

##bike = {'company':'ducati', 'model':['panigale v4', 'panigale v6', 'panigale spl edition'], 'engine':[675, 765, 850, 1000], 'color':['red', 'black', 'green', 'blue', 'white']}
##print(bike)
##print('What model do you want')
##model=input()
##print('What engine do you want')
##engine=int(input())
##print('What color do you want')
##color=input()
##if model in bike['model']:
##    print('The model of your motorcycle is a',model)
##else:
##    print('Not in the options')
##if engine in bike['engine']:
##    print('The engine of your motorcycle is a',engine)
##else:
##    print('Engine Not in the options')
##    print('Do you want a modification though?')
##    mod=input()
##    if mod=='Yes':
##        print('What engine do you want?')
##        engine2=input()
##        bike['engine'].append(engine2)
##        print('Okay, so your engine is going to be',engine2)
##        
##if color in bike['color']:
##    print('The color of your motorcycle is a',color)
##else:
##    print('Color Not in the options')
##    print('Do you want a modification though?')
##    mod=input()
##    if mod=='Yes':
##        print('What color do you want?')
##        color2=input()
##        bike['color'].append(color2)
##        print('Okay, so your color is going to be',color2)

##import random
##vowel=['a','e','i','o','u']
##abc=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
##ran=random.sample(abc,3)
##ranjoin=''.join(ran)
##def checkstrings(strr,strr2):
##    if strr[-1] in vowel and strr2[-1] in vowel:
##        if strr[-1]==strr2[-1]:
##            lst=list(strr2)
##            lst.reverse()
##            joinback=''.join(lst)
##            lst1=list(strr)
##            lst1.pop(-1)
##            joinback1=''.join(lst1)
##            concatenatee=joinback1 + joinback
##            print(concatenatee)
##        else:
##            lst=list(strr2)
##            lst.reverse()
##            joinback=''.join(lst)
##            concatenate=strr + joinback
##            print(concatenate)
##    elif strr[-1] not in vowel or strr2[-1] not in vowel:
##        lst2=list(strr)
##        lst2.pop(-1)
##        lst2.pop(-2)
##        lst2.pop(-3)
##        lst2.append(ranjoin)
##        joinbackforgot=''.join(lst2)
##        print(joinbackforgot)
##print('Enter string')
##strr=input()
##print('Enter another one')
##strr2=input()
##checkstrings(strr,strr2)


##month=7
##date=5
##year=2022
##print('0'+str(month)+'/'+'0'+str(date)+'/'+str(year))
##print('0'+str(date)+'/'+'0'+str(month)+'/'+str(year))

##vowel=['a','e','i','o','u']
##print('Enter a string')
##string=input()
##for num in range(0,len(string),1):
##    if num % 2!=0:
##        if string[num] in vowel:
##            string=string.replace(string[num],'-')
##print(string)
            
##colors=['red','blue','green','black','white']
##colors.insert(2,'yellow')
##print(colors)
##colors.remove('green')
##colors.insert(3,'orange')
##print(colors)
##colors.append('magenta')
##print(colors)
##colors.pop(0)
##print(colors)
##print(colors[0:4])
##colors.remove('blue')
##print(colors)

##while True:
##    print('enter number')
##    number=int(input())
##    if number % 10==0 and number!=10:
##        print('You got a multiple of 10 which is not 10')
##        break

dimensional=[['john','596','150509989'],['anna','10','101010100'],['chip','42','657687912'],['hello','6','212121212']]














































        
        
        
    

