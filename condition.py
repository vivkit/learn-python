devices = {"R1":"IOS", "R2":"NXOS", "R3":"XR"}

'''
node = input()
if node in devices:
    print (f"I can configure {devices[node]}")
else:
    print("I dont know")
'''

for items in devices:
    print(items)

for key,value in devices.items():
    print(key,value)

for key,value in devices.items():
    print(value)

