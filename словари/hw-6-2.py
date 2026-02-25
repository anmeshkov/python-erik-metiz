fav_languages = {
  "julia": "python",
  "henrietta": "python",
  "joe": "javascript",
  "chris": "java",
  "rosetta": "c++",
  "ellen": "c#",
  "james": "go",
}

friends_names = ["joe", "julia", "andrew"]

for name, lang in fav_languages.items():
  print(f"Hi {name.title()}!")
  if name in friends_names:
    print(f"\t {name.title()} i see you love {lang.title()} programming language!")