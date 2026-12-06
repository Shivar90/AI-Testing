def print_mul_arg(*shiv_list):
    # args - List
    for i in shiv_list:
        print(i)


print_mul_arg("Shiv")
print_mul_arg(2, 3, 1, 4, 3, 2, 2, 2, 2, 2, 2)
print_mul_arg("Shiv", "Reure")
print_mul_arg("Shiv", "Reure", "third element")
print_mul_arg("Rakesh", "Reure", "third element", 3.14)
print_mul_arg("Shiv", "reure", "third element", 3.14, True)