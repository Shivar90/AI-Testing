pb_global_b = 12

def my_function():
    pb_a = 10
    print(f"pb_a value:", pb_a)
    print(f"pb_global_b value:", pb_global_b)


print(f"pb_global_b value outside function:", pb_global_b)
# print(pb_a) # NameError: name 'pb_a' is not defined
my_function()