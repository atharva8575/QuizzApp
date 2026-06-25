from question import list
class game:
        def gamestart(self):
            i=0
            a=0
            b=0
            point=0
            x=len(list)
            while i <len(list):
                    print(list[i][0])
                    print(list[i][1])
                    print(list[i][2])
                    print(list[i][3])
                    print(list[i][4])

                    
                    
                    try:
                        ans = input("Enter your answer (a/b/c/d): ").lower()

                        if ans not in ["a", "b", "c", "d"]:
                            raise ValueError("Invalid option")
                            
                    except ValueError as e:
                        print(e)
                        print("Restart Game")
                        break



                    if(ans==list[i][5]):
                        print("Correct")
                        point=point+10
                        i=i+1;
                    else:
                        print("Wrong")
                        print("Your 10 point get deducted")
                        point=point-10
                        i=i+1
                        
                        

                    if(i==x):
                        if(point==100): 
                            print("You Won")
                            print("You Got 10 Points")
                            print("Sore:-",point)
                        else:
                            print("Your Score",point)
                            
                            print("Better Luck Next Time")

