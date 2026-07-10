# phones={'Iphone 8':200,'Iphone 9':300,'Iphone 12':600,'Iphone 10':400,'Iphone 11':500}
# var=phones.items()
# print(var)

# import random
# inte={}
# for v in range(1,11,1):
#     r=random.randint(5,150)
#     inte[r]=len(str(r))
# print(inte)

# lst=[]
# entries={'Santosh':['Male','13'],'Jayden':['Male','14'],'Kaavya':['Female','24']}
# print(entries)
# while True:
#     print('Would you want to add or remove entries?')
#     answer=input()
#     if answer=='add':
#         print('enter name')
#         name=input()

#         print('Enter gender')
#         gender=input()

#         print('enter age')
#         age=int(input())

#         entries[name]=[gender,age]
#         print(entries)

#     elif answer=='remove':
#         print(entries)
#         print('enter the name of the entry you want to remove')
#         name=input()
#         if name in entries:
#             del entries[name]
#             print(entries)
#         else:
#             print('Invalid')

# lst=[]
# dictt={'monday':2,'tuesday':2,'wednesday':2,'thursday':2,'friday':2,'saturday':3,'sunday':4}
# for v in dictt:
#     lst.append(dictt[v])
# print(lst)


# def idictt(dictt):
#     idictt={}
#     for k, v in dictt.items():
#         if v not in idictt:
#             idictt[v]=[k]
#         else:
#             idictt[v].append(k)
#     return idictt
# odictt = {1:3, 2:6, 3:3, 4:6, 5:3}
# idictt = idictt(odictt)
# print(idictt)

# lst=[]
# sports={'badminton':2, 'cricket':20, 'basketball':15}
# print('pick a sport:', list(sports.keys()))
# answer=input()
# num_players=sports[answer]
# print('enter in',num_players,'players')
# playername=[]
# for k in range(num_players):
#     players=input()
#     playername.append(players)
# sports[answer]=playername
# print(sports)

# dictt={'Santosh':'SpiderMan: Across the Spiderverse','Sachin':'SpiderMan: No Way Home','Aarnav':'The Batman'}
# print('Enter name',dictt)
# answer=input()
# print('Enter tv show')
# tvshow=input()
# dictt[answer]=tvshow
# print(dictt)

# volume=0
# def calculate():
#     l=int(input('Enter the length'))
#     w=int(input('Enter the width'))
#     h=int(input('Enter the height'))
#     v=l * w * h
#     return v
# volume=calculate()
# print('volume is',volume)

# print('enter a string of numbers seperated by spaces')
# answer=input()
# num=answer.split()
# for numbers in num:
#     if int(numbers) % 2==0:
#         print(int(numbers))

# lst=['santosh','sachin','aarnav']
# joined=''.join(lst)
# print(joined)

# import random
# lst=[]
# while True:
#     ran=random.randint(0,100)
#     lst.append(ran)
#     print(lst)
#     if 1 in lst and 2 in lst and 3 in lst and 4 in lst and 5 in lst and 6 in lst and 7 in lst and 8 in lst and 9 in lst and 10 in lst:
#         print('1-10 is in list')
#         break

import pygame
import random
pygame.init()
screen=pygame.display.set_mode((600,600))
from pygame.locals import QUIT
pygame.display.set_caption('Python 101')
clock=pygame.time.Clock()
def show_text(msg, x, y, colorcode, size):
    fontobj= pygame.font.SysFont('freesans', size)
    msgobj = fontobj.render(msg,False,colorcode)
    screen.blit(msgobj,(x, y))
var1=False
var2=False
color=(random.randint(0,255),random.randint(0,255),random.randint(0,255))
while True:
    clock.tick(10)
    screen.fill((0,0,0))
    pygame.draw.circle(screen,(color),(300,300),10)
    for event in pygame.event.get():
        if event.type==QUIT:
            pygame.quit()
            exit()
        if event.type==pygame.MOUSEBUTTONDOWN and event.button==1:
            (mx,my)=event.pos
            if mx >= 290 and mx <= 310 and my >= 290 and my <=310:
                color=(random.randint(1,255),random.randint(1,255),random.randint(1,255))
    pygame.display.update()