# parrot.py

prompt = "Скажи мне что-нибудь, и я тебе повторю.\n"
prompt += "Введите «quit», чтобы завершить программу: "

msg = ""
while msg.lower() != "quit":
  msg = input(prompt)
  
  if msg.lower() != "quit":
    print(msg + "\n")