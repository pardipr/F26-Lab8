# cylinder_tester
# Author: Pardip Rooprai
# Date: 11/27/2026
# Purpose: Lab8b Tester

from cylinder import Cylinder

def main():
    cylinder=Cylinder(2,7)
    print("Surface Area:", cylinder.surface_area())
    print("Volume:", cylinder.volume())
if __name__ == "__main__":
    main()
