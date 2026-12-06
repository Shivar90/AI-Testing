# Functions - reusable block of code. 
# Built in - Python guys
# User Defined / Custom

def add_water_in_utensil():
    print("put water in utensil")

def turn_on_gas():
    add_water_in_utensil()
    print("Turn on gas") 

def add_tealeaf_in_utensil():
    print("add tea")


def add_sugar():
    print("add sugar")

def stir_serve_tea():
    print("stir and wait for 2 minutes")
    print("wait till tea colour become light brown")
    print("serve tea")    


def make_some_tea():
    #add_water_in_utensil()
    turn_on_gas()
    add_tealeaf_in_utensil()
    add_sugar()
    stir_serve_tea()


make_some_tea()