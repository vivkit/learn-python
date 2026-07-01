#testing variables in python
Router_type = " ASR9K"
SW_version = "6.4.2"
Number_of_Nodes = 15
#print("Our network is made up of  " + str(Number_of_Nodes) + Router_type, "running S/W image" + SW_version)

My_network = f"Our network is made up of {Number_of_Nodes} {Router_type} running S/W image {SW_version}"
print(My_network)
