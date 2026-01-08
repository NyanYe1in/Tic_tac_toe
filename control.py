from display import Display

class Control:
    def __init__(self):
        self.input = input("")
        
    
    def select(self):
        try:
            if self.input == "1":
                return "0,0"
            elif self.input == "2":
                 return "0,1"
            elif self.input == "3":
                 return "0,2"
            elif self.input == "4":
                 return "1,0"
            elif self.input == "5":
                 return "1,1"
            elif self.input == "6":
                 return "1,2"
            elif self.input == "7":
                 return "2,0"
            elif self.input == "8":
                 return "2,1"   
            elif self.input == "9":
                 return "2,2"
        
            else:
                 raise ValueError
        except ValueError:
             print("Error")     

def changer():              
    control = Control().select()
    a,b = control.split(",")
    a = int(a)
    b = int(b)
    return a and b


print(changer())