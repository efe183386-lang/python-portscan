import socket
from datetime import datetime
import threading
import time

print("=== PORT TARAYICI ===\n")

ports = [
    20, 21, 22, 23, 25, 53, 67, 68,
    80, 110, 123, 135, 137, 138, 139,
    143, 161, 194, 443, 445, 465, 514,
    587, 993, 995, 1433, 1521, 2049,
    3306, 3389, 5432, 5900, 6379,
    8080, 8443
]

hedef_ip = input("Taramak İstediğiniz IP Adresi: ")

def tek_port_tarama(ip, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    
    result = s.connect_ex((ip, port))
    if result == 0:
        print(f"[+] Port {port} Açık.")
        with open("port_log.txt", "a", encoding="utf-8") as f:
            f.write(f"Port {port} acik. Tarih: {datetime.now()}\n")
            
    s.close()

def coklu_port_tarama():
    print("\n[+] Port Tarama Başlatıldı...\n")
    
    
    baslangic_zamani = time.time()
    
    
    threads = []

    for i in ports:
        t1 = threading.Thread(target=tek_port_tarama, args=(hedef_ip, i))
        threads.append(t1)  
        t1.start()          

    
    for t in threads:
        t.join()

    
    bitis_zamani = time.time()
    toplam_sure = round(bitis_zamani - baslangic_zamani, 2)
    
    print(f"\n[!] Port tarama {toplam_sure} saniyede başarıyla tamamlandı!")

coklu_port_tarama()
