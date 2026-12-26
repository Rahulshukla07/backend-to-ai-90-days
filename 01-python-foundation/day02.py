
# alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
# vowels = ['a','e', 'i','o', 'u']
# for alp in alphabet:
#     if alp in vowels:
#         print(f'This is a vowel: {alp}')
#     else:
#         print(f'This is a consonent : {alp}')


# for ch in "Rahul":
#     print(f'Each characton in name Rahul is: {ch}')



# for i in range (10):
#     print(f'I In range ifr 10 is {i}')

# for i in range (2,10):
#     print(f'I In range ifr 10 is {i}')


# for i in range (1,100,2):
#     print(f'Odd number is in range 1 to 100 is :{i}')

# for i in range (2,100,2):
#     print(f'Even number is in range 1 to 100 is :{i}')



# count = 1 
# while count <=10:
#     if count == 7:
#         print(f' Your number is came :{count}')
#     else:
#         print(f' Your number is not came :{count}')
#     count+=1


# count = 1 
# while count <=10:
#     if count == 7:
#         print(f' Your number is came :{count}')
#         break
#     else:
#         print(f' Your number is not came :{count}')
#     count+=1


# for i in range (10):
#     if i==2:
#         print(f' Your number is came  :{i}')
#         break
#     else:
#         print(f' Your number is not came :{i}')

# for i in range (10):
#     if i==2:
#         continue
#     print(i)


# name = "RAHUL"

# print(f'name at oth index is : {name[0]}')
# print(f'name at 1th index is : {name[1:2]}')
# print(f'name at 1th index is : {name[1:3]}')
# print(f'name at 1th index is : {name[1:5:2]}')
# print(f'name at 1th index is : {name[::-5]}')


# name = " Rahul shukla "
# updatedName = name.strip()
# updatedName = name.lower()
# updatedName = name.upper()
# print(f'Update name is :{updatedName}')

# name = "Rahul"
# print(name.split(",")) make list 
# print(name.())
# list = ['x','y','z']
# print("-".join(list))

# for i, ch in enumerate("RAHUL" , start=1):
#     print(f'Character in RAHUL is : {i}th - {ch}')


# names = ["Asha", "Ravi", "Test"]
# marks = [90, 75,89]
# for name, mark in zip(names, marks):
#     print(name, mark)


# while True:
#     age = input(f'Please enter your age : ')
#     if age.isdigit():
#         break
#     else:
#         print(f'Oh no your age can not be string it should be number.')


# enumerate se kisi naam ke har letter ke saath uska number print karo (1 se shuru).
# Username validation ko isalnum() + any() se dobara likho: kam se kam 5 character, ek digit zaroor.
# Do shabdon ka anagram check: sorted() + join se.
# while True se tab tak number maango jab tak sahi number na mile, phir uski table print karo.

# for index, name in enumerate("Rahul", start=1):
#     print( index, name)

# print(any(ch.isalnum() for ch in "jnjw12"))

# def printTable(num):
#     for i in range(1,11):
#         print(f'{i*num}')
    

# while True:
#     age = input('Enter the number:')
#     if age.isdigit():
#         printTable(int(age))
#         break
#     else:
#         print(f'Galat number h ye  dubara dalo')

