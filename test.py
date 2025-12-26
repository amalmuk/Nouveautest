from netmiko import ConnectHandler

device = {
    "address": "sandbox-iosxr-1.cisco.com",
    "ssh_port": 22,
    "username": "admin",
    "password": "C1sco12345",
    "device_type": "cisco_ios"
}

with ConnectHandler(ip=device["address"],
                    port=device["ssh_port"],
                    username=device["username"],
                    password=device["password"],
                    device_type=device["device_type"]) as ch:
    print(ch.send_command("show ip interface brief"))
    print(ch.send_command("show arp"))

    output1 = ch.send_command("show ip interface brief")
    output2 = ch.send_command("show arp")

# Écriture dans un fichier
print("\n")
print("Creer le fichier resultats_router.txt et copier le resultat")
with open("resultats_router.txt", "w") as f:
    f.write("===== show ip interface brief =====\n")
    f.write(output1 + "\n\n")
    f.write("===== show arp =====\n")
    f.write(output2 + "\n")

print("Fichier créé : resultats_router.txt")
print("\n")
