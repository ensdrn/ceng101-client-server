ENES DURAN
250444901

Nasıl çalıştırılır:
1.adım:öncelikle aynı anda kullanabileceğimiz 2 tane terminal açıyoruz
2.adım:sırayla 1.terminalde server.py dosyasını 2.terminalde cleint.py dosyasını çalıştırıyoruz
3.adım:istenilen uygun değerleri giriyoruz

Bind methodu:Sunucuyu belirli bir IP adresi ve port numarasına sabitler.
Listen methodu:Sunucuyu gelen bağlantıları dinlemeye ve sıraya almaya hazırlar.
Accept methodu:Bekleyen istemcinin bağlantısını kabul edip iletişimi başlatır.

Önemli not:Eğer ki istemciyi sunucuyu çalıştırmadan bağlanmaya çalışırsanız ConnectionRefusedError verecektir.Bağlantınızı reddedecektir

Eğer sunucu bir istemciyle konuşurken ikinci bir istemci bağlanmaya çalışırsa sunucuya bağlanacaktır ama işlem yapamayacaktır ilk bağlanan kişi işlem yapacak ve işlem bittiğinde server kendini kapatacağı için 2 istemci ConnectionResetError alacaktır.Hatanın açıklaması da Connection reset by peer (bağlantı karşı tarafça sıfırlandı) olacaktır 
