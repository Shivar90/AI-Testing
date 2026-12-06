my_list = [1, 2, 3]
# Indexing
print("element at the index 0 : ", my_list[0])
print("element at the index 1 : ", my_list[1])
print("element at the index 2 : ", my_list[2])

my_list.append(4)
print(my_list)


my_list.append(5)
print(my_list)


# extend() - Append a new list
my_list.extend([7, 8, 10, 9])
print(my_list)


# insert()
my_list.insert(1,"Reure")
print(my_list)
print(len(my_list))

my_list.insert(0, 0)
print(my_list)

my_list[1] = "Rakesh"
print(my_list)

my_list.remove("Rakesh")
print(my_list)

my_copy_list = my_list.copy()
print(my_list)
print(my_copy_list)

print("***************************************")
my_copy_list.remove("Reure")

print(my_list)
print("___________________________________________")
print(my_copy_list)