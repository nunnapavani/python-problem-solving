# list=[1,2,3,4]
# i=0
# while i<len(list):
#     print(list[i])
#     i+=1

# strings="pavani"
# i=0
# while i<len(strings):
#     print(strings[i])
#     i+=1


# dic={
#     "name":"pavani",
#     "age":23,
#     "gender":"female"
#     }
# items=list(dic.items())
# i=0
# while i<len(items):
#     key,value=items[i]
#     print(key,value)
#     i+=1

# def find_lcm(a,b):
#     lcm=max(a,b)
#     while True:
#         if lcm%a ==0 and lcm%b==0:
#             return lcm
#         lcm+=1
# num1=int(input("enter the number:"))
# num2=int(input("enter the second number:"))
# result=find_lcm(num1,num2)
# print(f"num1,num2 lcm is{result}")        


# def find_gcd_while_loop(a, b):
#     # Repeat the process until the remainder (b) becomes 0
#     while b != 0:
#         # a becomes b, and b becomes the remainder of a divided by b
#         a, b = b, a % b
#     return a

# # Example usage:
# num1 = 34
# num2 = 22

# result = find_gcd_while_loop(num1, num2)
# print(f"The GCD of {num1} and {num2} is: {result}")

import math
def lcm(a,b):
    n=max(a,b)
    while(n<=a*b):
        if (n%a==0 and n%b==0):
            return n
        n+=1
a=3
b=7   


def gcd(a,b):
    n=min(a,b)
    while(n>=1):
        if(a%n==0 and b%n==0):
            return n
        n-=1
a=3
b=7
#print(gcd(a,b))   

#decimal to integer
def decimal_to_binary(n):
    s=""
    while(n>0):
        r=n%2 #octal replace 2 in 8
        s=str(r)+s
        n=math.floor(n/2)
    return s
#print(decimal_to_binary(24))    

#binary to decimal
def bin_to_dec(s):
    n=len(s)
    i=0
    dec=0
    while(i<n):
        if(s[i]=='1'):
            dec=dec+2**(n-i-1)#dec=dec+(1<<(n-i-1))
        i+=1    
    return dec
bin=decimal_to_binary(46)
#print(bin_to_dec("1010"))


#removing duplicates
def remove_dups(arr):
    freq={}
    res=[]
    i=0
    while(i<len(arr)):
        if (arr[i] in freq):
            freq[arr[i]]+=1
        else:
            freq[arr[i]]=1
            res.append(arr[i])
        i+=1
    return res 
arr=[2,3,4,5,4,6,4]
#print(remove_dups(arr))


def rotate(arr,k):
    n=len(arr)
    i=0
    while(i<k%n):
        last=arr[n-1]
        j=n-1
        while(j>0):
            arr[j]==arr[j-1]
            j-=1
        arr[0]=last
        i+=1
        return arr
#print(rotate([1,2,3,4,5,6],2))
#find the largest substring with out dumps
def generate(string):
    s=string
    n=len(s)
    i=0
    big_sub=""
    while(i<n):
        ss=""
        j=i
        while(j<n):
            if s[j] in ss:
                break
            ss+=s[j]
            if len(ss)>len(big_sub):
                big_sub=ss  
            j+=1           
        i+=1
    print(big_sub)
    print(len(big_sub)) 
generate("banana")

#given string generate substring and inside find a largest substring
def largest_palindrome(s):
    longest = ""
    i = 0
    while i < len(s):
        j = i
        ss = ""
        while j < len(s):
            ss += s[j]
            if ss == ss[::-1] and len(ss) > len(longest):
                longest = ss
            j += 1
        i += 1
    return longest

print(largest_palindrome("banana"))