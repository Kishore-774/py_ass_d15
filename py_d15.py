class students:
    def studentdetails(self):
        self.roll_no = int(input("Enter your roll_no: "))
        self.name =input("Enter your name: ")
        
        self.sub1 =int(input("Enter your HTML mark: "))
        self.sub2 =int(input("Enter your CSS mark: "))
        self.sub3 =int(input("Enter your JAVASCRIPT mark: "))
        self.sub4 =int(input("Enter your REACT JS mark: "))
        self.sub5 =int(input("Enter your PYTHON mark: "))
        
        self.total=self.sub1 + self.sub2 + self.sub3 + self.sub4 + self.sub5
        
        self.avg=self.total//5
        
        self.per=(self.total/500)*100

    def studentdisplay(self):
        print("roll_no: ", self.roll_no, "name: ", self.name, "your total mark: ", self.total, "your average: ", self.avg, "your percentage: ",self.per, "%")
s1=students()

s1.studentdetails()

s1.studentdisplay()
        
        
1