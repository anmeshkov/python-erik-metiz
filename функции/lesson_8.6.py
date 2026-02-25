
def make_album(album_name, artist_name):
  album = {}
  
  if album_name:
    album['album'] = album_name
  else:
    album['album'] = ''
    
  if artist_name:
    album['artist'] = artist_name
  else:
    album['artist'] = ''
    
  return album


while True:
  album_val = input("Введите название альбома: ")
  print("Для выхода введите q.")

  if (album_val.lower().strip() == 'q'):
    break

  artist_val = input("Введите название артиста: ")
  
  if (artist_val.lower().strip() == "q"):
    break
  
  print(make_album(album_val, artist_val))