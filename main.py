
import string

string=input("Enter a String: ")
character=input("Enter your own Character: ")

a=0
count=0

while(a<len(string)):
    if string[a]==character:
        count=count+1
    a=a+1

print("The Totoal Number of Times",character,"Has Occured is: ",count)