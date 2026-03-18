
#    fn   sn       nextnum
# 0  1   1        2           3 5 8 13 21 -----fibonaci
# fn sn  nxnum

# num=int(input("fibo values: "))

# fn=0
# sn=1


# while(num!=0):
#     print(fn,end=" ")# 0
#     nextnum=fn+sn#  0+1 =1
#     fn=sn
#     sn=nextnum
#     num-=1

#primenumber 7 ,1 24 

#the number which is divisible by one and itself

# 9  - 9 , 1 - 2 
# 24 - 8, 3, 24 - 3

num = int(input("Enter the number"))

if(num>1):
    for i in range(2, num):
        if(num %i==0):
            print(num,"Its not a prime no")
            break
    else:
        print(num,"is a prime number")

else:
    print(num,"is not a prime no")

#start from 2 , num(7)

#= 2 3 4 5 6 

# 7%2
# 7%3
# 7%4
# 7%5
# 7%6  prime
#

#8%2==0

# 8%3
# 8%4
# 8%5
# 8%6
# 8%7