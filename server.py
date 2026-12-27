import socket
HOST = '127.0.0.1'
PORT = 5001
server = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
server.bind((HOST,PORT))
server.listen(1)
print("Sunucu 127.0.0.1:5001 adresinde dinliyor...")
conn,addr = server.accept()
print("Bağlantı geldi:")
print(addr)
conn.sendall("Toplama sunucusuna hoş geldiniz!\n".encode('utf-8'))
conn.sendall("Lütfen birinci sayıyı girin: ".encode('utf-8'))
sayi1_str = conn.recv(1024).decode('utf-8')
conn.sendall("Lütfen ikinci sayıyı girin: ".encode('utf-8'))
sayi2_str = conn.recv(1024).decode('utf-8')
sayi1 = int(sayi1_str)
sayi2 = int(sayi2_str)
toplam = sayi1 + sayi2
print(f"Gelen sayılar: {sayi1} ve {sayi2} -> sonuç: {toplam}")
sonuc_mesaji = f"Sonuç: {sayi1} + {sayi2} = {toplam}"
conn.sendall(sonuc_mesaji.encode('utf-8'))
conn.close()
server.close()
print("İstemci bağlantısı kapandı.")


