array = [
    'andre',
    'meshkov',
    'konan',
    'varvar'
]

print(f'Hello {array[1].title()} {array[-1].title()}')

array.append('Nikolaevich')

print(f'Hello {array[1].title()} {array[-1].title()}')

array.insert(0, 'Vovan')

print(f'Hello {array[1].title()} {array[-1].title()}')