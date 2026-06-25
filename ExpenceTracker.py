print("Hello and welcome!")
print("Manage your expenses effortlessly, stay within budget, and achieve your financial goals with confidence.")


class expence:
    dictincome={}
    dictexpendicture={}
    money=0
    exp=0
    i=0
    j=0
   
       
    def incom_add(self):
            print("Enter The Income Sources")
            source=input("Enter The Income Source name :-")
            ammount=0
            try:
                     ammount=int(input("Enter The ammount:-"))
            except Exception as e:
                       print(f"Only Enter the Number {e}")
               
            self.dictincome[self.i]={
                       "source":source,
                      "ammount":ammount
            }
                
            self.money=self.money+ammount
                
            self.i=self.i+1
    
    def expenceadd(self):
                print("Enter Your Expence")
                source=input("Enter The expendicture source :-")
                ammount=0
                try:
                     ammount=int(input("Enter The ammount:-"))
                except Exception as e:
                       print(f"Only Enter the Number {e}")
               
                
                self.dictexpendicture[self.j]={
                      "source":source,
                      "ammount":ammount
                }
                self.j=self.j+1
                
                
                self.exp=self.exp+ammount
                
                self.money=self.money-ammount
    
    def balance(self):
           print(f"Available balance is= {self.money}")

    def incomesource(self):
                print("These is Yors Income Soureces:")
                for key,val in self.dictincome.items():
                    print(key,val)
    def allexp(self):
           print("These is list of total expendicture:")
           for key,val in self.dictexpendicture.items():
                       print(key,val) 
    
    def allexpendi(self):
            print(f"total expendicture= {self.exp}")
    
    def allclear(self):
            self.dictincome={}
            self.dictexpendicture={}
            self.money=0
            self.exp=0
            self.i=0
            self.j=0
    
           
           
           
    
           

           
           

c=expence()
# dictincome={}
# dictexpendicture={}
# money=0
# exp=0
# i=0
# j=0
while True:
    print("Please Select Option")
    print("1 For Income Adding")
    print("2 For Expence Adding")
    print("3 For Availabel Balance")
    print("4 For Checking all Income Sources")
    print("5 track all your expences")
    print("6 total expendicure")
    print("7 Clear History")
    print("8 stop")
    num=0
    try:
         num=int(input("Please Select Your Option Enter Here :- "))
         
    except Exception as e:
           print(f"Only Enter the Number {e}")

    
    match num:
        case 1:
                
            c.incom_add()             

        case 2:
                
            c.expenceadd()
        
        case 3:
          
            c.balance()

        case 4:

         
            c.incomesource()

        case 5:
              
                c.allexp()

        case 6:   
         
            c.allexpendi()
        
        case 7:
                
                c.allclear()
                
        case 8:
                break

