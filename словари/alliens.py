aliens = []

for val in range(30):
    alien = {"color": "green", "point": 5, "speed": "slow"}
    aliens.append(alien)

print(f"max aliens = {len(aliens)}")
for alien in aliens[:3]:
  print(alien)
  
for alien in aliens[:3]:
  if alien["color"] == "green":
    alien["color"] = "yellow"
    alien["point"] = 10
    alien["speed"] = "slow"
    
for alien in aliens[:5]:
  print(alien)