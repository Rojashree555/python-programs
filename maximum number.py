my_list=[12,15,30,45]
max=max(my_list)
print(max)

my_list=[12,15,30,45]
max=my_list[0]
for i in my_list:
    if i >max:
        max=i

        print(f"The maximum number is {max}")

