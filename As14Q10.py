largest=lambda no1,no2,no3 :no1 if no1>no2 and no1>no3 else no2 if no2>no1 and no2>no3 else no3
def main():
       value1=int(input("enter first value:"))
       value2=int(input("enter second value:"))      
       value3=int(input("enter third value:"))      
       
       Ans=largest(value1,value2,value3)
       print("data after sort:",Ans)



if __name__ == "__main__":
    main()