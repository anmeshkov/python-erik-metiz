# parrot.py

prompt = "Скажи мне что-нибудь, и я тебе повторю.\n"
prompt += "Введите «quit», чтобы завершить программу: "

flag = True
while flag:
  msg = input(prompt)
  
  if msg.lower() == "quit":
    flag = False
  else:
    print(msg)