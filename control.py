
class Control:
    def __init__(self,user_input):
        self.user_input = user_input
        self.map = {
             "1":(0,0), "2":(0,1), "3":(0,2),
             "4":(0,0), "5":(0,1), "6":(0,2),
             "7":(0,0), "8":(0,1), "9":(0,2),
             
        }
    
    def get_coord(self):
        coords = self.map.get(self.user_input)
        if coords:
            return coords
        else:
            return None

    def changer(self):              
        coords = self.get_coord()
        if coords:
            a,b = coords
            return a,b
        return None,None
        


