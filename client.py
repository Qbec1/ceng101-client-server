import socket

HOST = "127.0.0.1"
PORT = 5000

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
  client_socket.connect((HOST, PORT))
  print("Sunucuya bağlanıldı.")

  # Karşılama ve ilk sayı isteğini alma
  hosgeldin = client_socket.recv(1024).decode("utf-8")
  print(f"Sunucu: {hosgeldin}", end="")

  while True:
    mesaj = client_socket.recv(1024).decode("utf-8")
    if not mesaj:
      break

    print(f"Sunucu: {mesaj}")
    if mesaj.startswith("Sonuç:"):
      break
    
    if "sayıyı girin" in mesaj:
      girdi = input("> ")
      client_socket.sendall(girdi.encode("utf-8"))

except ConnectionRefusedError:
  print("Hata: Sunucuya bağlanılamadı. Sunucunun çalıştığından emin olun.")
finally:
  client_socket.close()
  print("Bağlantı kapatıldı.")