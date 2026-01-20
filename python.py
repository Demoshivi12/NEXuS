import random
import string
print("wlcome ")
def main():
    
    length=int(input("enter the length of password:"))
    lowerD =string.ascii_lowercase
    upperD= string.ascii_uppercase
    digitD= string.digits
    symbolsD=string.punctuation
    combine=lowerD+upperD+digitD+symbolsD
    x=random.sample(combine,length)
    Password= "".join(x)
    print(Password)
    main()
main()




