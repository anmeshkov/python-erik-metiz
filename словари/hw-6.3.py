rivers_countries = {
    'nile': ['Egypt', 'Sudan', 'Ethiopia', 'Uganda', 'South Sudan', 'Kenya', 'Tanzania'],
    'amazon': ['Brazil', 'Peru', 'Colombia', 'Ecuador', 'Bolivia', 'Venezuela'],
    'yangtze': ['China'],
    'mississippi': ['United States'],
    'yenisei': ['Russia', 'Mongolia'],
    'huanghe': ['China'],
    'ob': ['Russia', 'Kazakhstan'],
    'parana': ['Brazil', 'Paraguay', 'Argentina'],
    'congo': ['Democratic Republic of the Congo', 'Republic of the Congo', 'Central African Republic', 'Cameroon', 'Angola'],
    'amur': ['Russia', 'China']
}

for key, val in rivers_countries.items():
  print(f"Река {key.title()} протекает в следующих странах: {", ".join(val)}")
