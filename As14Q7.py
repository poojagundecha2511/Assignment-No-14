divide=lambda No : No % 5==0
def main():
        Data=[1,2,3,4,5,6,7,8,9,10]
        for No in Data:
           
            Ans=divide(No)
            print("data after sort:",Ans)



if __name__ == "__main__":
  main()