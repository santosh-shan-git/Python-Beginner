##How many days left in the month
# def date(m,d):
#     if m==1:
#         left=31-d
#         return left
#     if m==2:
#         left=28-d
#         return left
#     if m==3 or m==4 or m==5 or m==6 or m==7:
#         if m %2!=0:
#             left=31-d
#             return left
#         if m %2==0:
#             left=30-d
#             return left
#     if m==8 or m==9 or m==10 or m==11 or m==12:
#         if m %2!=0:
#             left=30-d
#             return left
#         if m %2==0:
#             left=31-d
#             return left
# print('What is the month number?')
# monthinput=int(input())
# print('what is the date number?')
# dateinput=int(input())
# result=date(monthinput,dateinput)
# print(result)

# print(type(23))
# print(type(-56.7))
# print(type(True))
# print(type(False))

# print('whats your name')
# name=input()
# print('good morning',name)

# for num in range(1,11,1):
#     print(num)

# print('type a word')
# word1=input()
# print('type another word')
# word2=input()
# if len(word1) < len(word2):
#     print(word1,'is smaller')
# elif len(word1) == len(word2):
#     print('both are equal')
# else:
#     print(word2,'is smaller')

# sum=0
# dictt={'milk':1,'bread':1.5,'cheese':2}
# for v in dictt:
#     dictt[v]=dictt[v]*5
#     print(dictt[v])
#     sum=dictt[v]+sum
# print(sum)


# print('whats your age')
# age=int(input())
# if age < 0:
#     print('not possible')
# if age >=0 and age <=12:
#     print('Childhood')
# if age >=13 and age <=20:
#     print('Adolescence')
# if age >=21 and age <=35:
#     print('Early Adulthood')
# if age >=36 and age <=50:
#     print('Middle Adulthood')
# if age >=51 and age <=65:
#     print('Late Adulthood')
# if age >=66:
#     print('Elder')


# import random
# while True:
#     ran=random.randint(10,99)
#     print(ran)
#     if ran % 11==0:break

# lst=[]
# family={'me':13, 'pet':3, 'dad':45, 'mom': 42, 'brother': 15, 'sister':9} 
# for num in family:
#     lst.append(family[num])
# print(min(lst))
# print(max(lst))

##replace word w/ hashtag
# print('enter a word')
# word=input()
# print('enter a letter')
# letter=input()
# for v in word:
#     if v==letter:
#         print('#',end='')
#     else:
#         print(v, end='')















