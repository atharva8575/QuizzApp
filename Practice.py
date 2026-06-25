# Q1: Write a Python program to get a string from a given string where all occurrences of its first char have 
# been changed to '$', except the first char itself.
# Sample String : 'restart'
# Expected Result : 'resta$t'



# str=input("Enter The String : ")
# fri=str[0]
# s=fri
# for i in range(1,len(str)):
#     if str[i]==fri:
#         s=s+"$"
#     else:
#         s=s+str[i]
    
# print(s)


# Q2: Write a Python program to remove the characters which have odd index values of a given string.

# str=input("Enter the String :")
# s=""
# for i in range(0,len(str)):
#     if i%2==0:
#         s=s+str[i]
# print(s)


# Q3:Write a Python program to convert a given string into a list of words.

# str="I gvg jjnd lkmkdk xmkdk"
# ans=str.split()
# print(ans)

#Q4:Check if two strings are anagrams of each other

# a=[0]*26
# s="abch"
# b="bcah"

# if(len(s)!=len(b)):
#     print("false")
# for i in range (len(s)):
#     a[ord(s[i])-ord('a')]+=1
#     a[ord(b[i])-ord('a')]-=1

# flag=True
# for i in range (0,len(a)):
#     if a[i]!=0:
#         flag=False
#         break
    

# if(flag):
#     print(True)
# else:
#     print(False)
   

# Q5:Rotate a list to the right by k steps in-place
# [1,2,3,4,5,6,7], k=3 → [5,6,7,1,2,3,4]


# def rotation(list,f,l):
#     while f<=l:
#         temp=list[f]
#         list[f]=list[l]
#         list[l]=temp
#         f=f+1
#         l=l-1

# list=[1,2,3,4,5,6,7]
# f=0
# l=len(list)-1

# k=3
# rotation(list,0,l)
# rotation(list,0,k-1)
# rotation(list,k,l)
# print(list)



# Q6:Write a Python script to concatenate the following dictionaries to create a new one.

# dict={}

# dic1={1:10, 2:20}
# dic2={3:30, 4:40}
# dic3={5:50,6:60}

# dict.update(dic1)
# dict.update(dic2)
# dict.update(dic3)

# print(dict)

# {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60}



# Q7:Write a Python script to print a dictionary where the keys are numbers between 1 and 15 (both included) 
# and the values are the square of the keys.

# list=[x*x for x in range(1,16)]
# dict={x: x*x for x in range(1,16)}
# set={x*x for x in range(1,16)}
# print(dict)
# print(list)
# print(set)



# Q8:Write a Python program to map two lists into a dictionary.

# a=[1,2,3,4]
# b=[1,4,9,16]
# d=dict(zip(a,b))
# print(d)

#