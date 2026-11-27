#define the class cylinder
# Author: Pardip Rooprai
# Date: 11/27/2026
# Purpose: Lab8b
import math   # volume: 2pi r^2 h

class Cylinder:
    
    def __init__(self,height=1,radius=1):
        self.height = height
        self.radius = radius
        
    def volume(self):
        # To-DO: complete this method
        return 2*3.14*(self.radius)**2*self.height        
    
    def surface_area(self):
        top = 3.14 * (self.radius)**2
        return (2*top) + (2*3.14*self.radius*self.height)
