class SubfieldInAI:

    @staticmethod
    def subfields():
        fields = [
            "Machine Learning",
            "Neural Networks",
            "Vision",
            "Robotics",
            "Natural Language Processing"
        ]

        print("Sub-fields in AI are:")

        for field in fields:
            print(field)
            
    def OddEven():
        num = int(input("Enter a number:"))
        if num % 2== 0:
            print(f"{num} is Even number")
        else:
            print(f"{num} is Odd number")

    def Eligible():
        gender = input("Your gender:")
        age =int(input("Your Age:"))

        if (gender.lower() == "male" and age >= 21) or (gender.lower() =="female"and age >= 18):
            print("ELIGIBLE")
        else:
            print("NOT ELIGIBLE")
            
    def percentage():
        Subject1= int(input("Enter the mark of Subject1"))
        Subject2= int(input("Enter the mark of Subject1"))
        Subject3= int(input("Enter the mark of Subject1"))
        Subject4= int(input("Enter the mark of Subject1"))
        Subject5= int(input("Enter the mark of Subject1"))
        Total = Subject1+Subject2+Subject3+Subject4+Subject5
        Percentage = (Total/500)*100
        print("Subject1=",Subject1)
        print("Subject2=",Subject2)
        print("Subject3=",Subject3)
        print("Subject4=",Subject4)
        print("Subject5=",Subject5)
        print("Total : ",Total)
        print("Percentage : ",Percentage)

    def triangle():
        Height = int(input("Enter Height value here: "))
        Breadth = int(input("Enter Breadth value here: "))
        Height1 = int(input("Enter Height1 value here: "))
        Height2 = int(input("Enter Height2 value here: "))
        Breadth2 = int(input("Enter Breadth2 value here: "))

        Area_formula = (Height * Breadth) / 2
        Perimeter_formula = Height1 + Height2 + Breadth2

        return (f"Height:{Height}\n"
                f"Breadth:{Breadth}\n"
                f"Area formula = (Height*Breadth)/2\n"
                f"Area of Triangle:{Area_formula}\n"
                f"Height1:{Height1}\n"
                f"Height2:{Height2}\n"
                f"Breadth:{Breadth2}\n"
                f"Perimeter formula = Height1+Height2+Breadth\n"
                f"Perimeter of Triangle:{Perimeter_formula}")
     
  