import socket
from datetime import datetime
import threading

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
        print(f"Port {port} Açık.")
        with open("log.txt", "a") as f:
            f.write(f"\nPort {port} acik. Tarih: {datetime.now()}")
    
    s.close()

def coklu_port_tarama():
    print("\n[+] Port Tarama Başlatıldı...\n")
    for i in ports:
        t1 = threading.Thread(target=tek_port_tarama, args=(hedef_ip, i))
        t1.start()

coklu_port_tarama()
