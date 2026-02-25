countries = [
  'Russia',
  'Armenia',
  'Georgia',
  'China',
  'Japan'
]

print(f'{countries}')

print(f'{sorted(countries)}')

print(f'{sorted(countries, reverse=True)}')

countries.reverse()
print(f'{countries}')

countries.reverse()
print(f'{countries}')

countries.sort()
print(f'{countries}')

countries.sort()
print(f'{countries}')

print(f'{len(countries)}')

for i in range(len(countries)):
  print(f'-> {countries[i]} <-')