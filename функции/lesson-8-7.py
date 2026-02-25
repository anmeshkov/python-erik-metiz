first_array = ['mike', 'john', 'bob', 'alice', 'susan']
second_array = []

def modify_array(first_arr, last_arr):
    while first_arr:
        name = first_arr.pop()
        last_arr.append(name)
        print(f"Hello, {name}.title()")
    
print(first_array)
print(second_array)
print("----")

modify_array(first_array, second_array)

print(first_array)
print(second_array)
print("----")