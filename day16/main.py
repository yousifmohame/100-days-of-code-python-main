# =============== Day 16 ===============
# from turtle import Turtle, Screen

# timmy = Turtle()

# timmy.shape("turtle")
# timmy.color("red")
# timmy.forward(100)

# my_screen = Screen()
# print(my_screen.canvheight)
# my_screen.exitonclick()

# from prettytable import PrettyTable

# table = PrettyTable()

# table.add_column("PoKemon Name", ["pikachu", "Squirtle", "Charmander"])
# table.add_column("Type", ["Electric", "Water", "Fire"])
# table.align = "l"

# print(table)

from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

play_on = True

main_menu = Menu()
coffee_maker = CoffeeMaker()
money = MoneyMachine()

while play_on:
    
    ask_user = input(f"What would you like? {main_menu.get_items()}: ").lower()
    if ask_user == "off":
        play_on = False
    elif ask_user == "report":
        coffee_maker.report()
        money.report()
    else :
        menu_item = main_menu.find_drink(ask_user)
        if menu_item is not None:
            if coffee_maker.is_resource_sufficient(menu_item) and money.make_payment(menu_item.cost) :
                coffee_maker.make_coffee(menu_item)
