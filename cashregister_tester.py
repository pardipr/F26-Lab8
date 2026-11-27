# cashregister_tester
# Author: Pardip Rooprai
# Date: 11/27/2026
# lab8c Tester

from cashregister import CashRegister
def main():
    register=CashRegister()
    register.addItem(15.00)
    register.addItem(20.00)
    print("Count:", register.getCount(), "Total:", register.getTotal())
    register.undo()
    print("Count:", register.getCount(), "Total:", register.getTotal())

if __name__ == "__main__":
  main()
