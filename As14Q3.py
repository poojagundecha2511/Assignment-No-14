maxnum=lambda No1,No2:No1 if No1 > No2 else No2

def main():
    Value1=int(input("enter first value:"))
    Value2=int(input("enter second value:"))
    Ans=maxnum(Value1,Value2)
    print("maximum value is:", Ans)
if __name__=="__main__":
    main()
