array = [value for value in range(1, 1_000_000 + 1)]

print(min(array))
print(max(array))
print(sum(array))

array2 = [value for value in range(1, 21, 2)]
print(array2)

#
array3 = []
for val in range(3, 31):
  if val % 3 == 0:
    array3.append(val)

print(array3)
#

array4 = [val ** 3 for val in range(1, 11)]
for val in array4:
  print(val)