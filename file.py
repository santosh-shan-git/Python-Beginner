##print('enter name')
##n=input()
##print('enter birthdate')
##bday=input()
##print('enter city you live in')
##c=input()
##npass=n.upper()
##b=bday.split('/')
##bjoin=''.join(b)
##bpass=bjoin[0:4]
##cityup=c.upper()
##citypass=cityup[0:3]
##print(npass + bpass + citypass)

##word=open('words.txt','r')
##for num in word:
##    print(num.strip('\n'))
##word.close()    

##country=open('countries.txt','w')
##country.write('Russia'+'\n'+'Ukraine'+'\n'+'India'+'\n'+'U.S.A'+'\n'+'Afganistan'+'\n')
##country=open('countries.txt','r')
##for num in country:
##    print(num.strip('\n'))
##country.close()

##import random
##sums=0
##numbers=open('nums.txt','w')
##for num in range(1,1001,1):
##    ran=random.randint(1,10000)
##    numbers.write(str(ran)+'\n')
##numbers=open('nums.txt','r')
##for numbs in numbers:
##    print(numbs.strip('\n'))
##    sums=sums + int(numbs)
##print('sum='+str(sums))
##numbers.close()

print('enter name of file')
filename=input()
names=open(filename+'.txt','w')
names.write('Fred Flintstone' + '\n' + 'Ben Dover' + '\n' + 'Joe Heffery' + '\n')
names=open(filename+'.txt','r')
for num in names:
    flint=num[0] + num[5:15]
    flint=flint.lower()
    print(flint)
names.close()

