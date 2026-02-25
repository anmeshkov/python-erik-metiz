user = {
  "first_name": "Amanda",
  "last_name": "Bryan",
  "age": "32",
  "city": "Weforoja",
  "email": "fek@gezupoz.sh",
}

print(f"Some info about {user['first_name']} {user['last_name']}: ")
print(f"\tage: {user['age']}")
print(f"\tcity: {user['city']}")
print(f"\temail: {user['email']}")


languages = {
  "python": "Высокоуровневый язык программирования, известный своей простотой и читаемостью.",
  "javascript": "Язык программирования для веб-разработки, позволяющий создавать интерактивные сайты.",
  "java": "Объектно-ориентированный язык, широко используемый для приложений и Android-разработки.",
  "c++": "Язык общего назначения с поддержкой объектно-ориентированного программирования и высокой производительностью.",
  "c#": "Язык от Microsoft для разработки приложений на платформе .NET, с сильной типизацией."
}

print("\nSome programming languages and their descriptions:\n")
for lang in languages:
  print(f"{lang.title()}:\n  {languages[lang]}")