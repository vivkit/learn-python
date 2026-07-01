#Built in methods

IP = "192.168.1.1"
#print (dir(IP))

#New_IP = IP.replace("192", "172").replace("168", "16")
New_IP = IP.split(".")
print (New_IP)

print(type(New_IP))
print(New_IP[1])
print(New_IP[0:1])

New_IP.append("255.255.255.0")
print(New_IP)