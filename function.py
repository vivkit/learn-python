def ospf_process (process_id, network, mask, area):
    print(f" router ospf {process_id} \n network {network} area {area}")
ospf_process ("20", "20.1.1.0", "255.255.255.128", "20")
