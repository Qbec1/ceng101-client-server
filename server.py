import socket

HOST = "127.0.0.1"
PORT = 5000

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen(1)

print(f"Sunucu {HOST}:{PORT} adresinde dinliyor...")

while True:
  conn, addr = server_socket.accept()
  print(f"Bağlantı geldi: {addr}")

  try:
    conn.sendall("Toplama sunucusuna hoş geldiniz!\n".encode("utf-8"))
    while True:
      conn.sendall("Lütfen birinci sayıyı girin: ".encode("utf-8"))
      data = conn.recv(1024).decode("utf-8").strip()
      if not data:
        raise ConnectionError("İstemci bağlantıyı kapattı.")
      try:
        sayi1 = float(data)
        break
      except ValueError:
        conn.sendall(
            "Hata: Geçersiz giriş, lütfen bir sayı girin.\n".encode("utf-8")
        )
    while True:
      conn.sendall("Lütfen ikinci sayıyı girin: ".encode("utf-8"))
      data = conn.recv(1024).decode("utf-8").strip()
      if not data:
        raise ConnectionError("İstemci bağlantıyı kapattı.")
      try:
        sayi2 = float(data)
        break
      except ValueError:
        conn.sendall(
            "Hata: Geçersiz giriş, lütfen bir sayı girin.\n".encode("utf-8")
        )
    sonuc = sayi1 + sayi2
    s1_str = int(sayi1) if sayi1.is_integer() else sayi1
    s2_str = int(sayi2) if sayi2.is_integer() else sayi2
    sonuc_str = int(sonuc) if sonuc.is_integer() else sonuc

    mesaj = f"Sonuç: {s1_str} + {s2_str} = {sonuc_str}"
    conn.sendall(mesaj.encode("utf-8"))
    print(f"Gelen sayılar: {s1_str} ve {s2_str} → Sonuç: {sonuc_str}")

  except ConnectionError:
    print("İstemci bağlantıyı beklenmedik şekilde kapattı.")
  finally:
    conn.close()
    print("İstemci bağlantısı kapandı.")