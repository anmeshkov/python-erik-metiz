name = 'andrew meshkov'
print(name.title())

print(name.upper())
print(name.lower())

first_name = 'Andrew'
last_name = 'Meshkov'

full_name = f'{first_name} {last_name}'
message = f"Hello user: {full_name.title()}"
print(message)

for i in range(5):
    print(message)

new_msg = 'Some lorem text '
new_msg2 = 'Some lorem text'

print(new_msg == new_msg2)
print(new_msg.strip() == new_msg2)