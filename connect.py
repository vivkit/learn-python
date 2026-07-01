from netmiko import ConnectHandler

import csv
with open('hosts.csv') as csvfile:
    readCSV = csv.reader(csvfile, delimiter=";")
    ip_list = []
    for row in readCSV:
        IPS = row[1]
        ip_list.append(IPS)
    print(ip_list)

for ip in ip_list:
    device = ConnectHandler(device_type="cisco_ios_telnet", ip=ip, username="cisco", password="cisco")
    output = device.send_command("sh start | i hostname")
    print ("######################")
    output = device.send_command("sh ver")
    print (output)
    device.disconnect()
