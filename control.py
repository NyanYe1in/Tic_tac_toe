from display import Display
display_func = Display()
class Control:
    def __init__(self,input):
        self.input = input
    def select(self):
        if self.input:
            try:
                if self.input == "1":
                    return display_func.display(0,0)
            except ValueError:
                print("error")

            
