from ipaddress import IPv4Network,IPv4Address
def analyze(data):
    parent=IPv4Network(data["network"],strict=True)
    reserved=[IPv4Network(s,strict=True) for s in data.get("reserved",[])]
    for i,net in enumerate(reserved):
        if not net.subnet_of(parent) or any(net.overlaps(x) for x in reserved[:i]):raise ValueError("Overlapping or out-of-range reservation")
    used=reserved.copy();rows=[];names=set()
    for req in sorted(data["segments"],key=lambda x:-x["hosts"]):
        hosts=req["hosts"];name=req["name"]
        if type(hosts) is not int or hosts<1 or name in names:raise ValueError("Invalid request or duplicate name")
        names.add(name);bits=max(2,(hosts+1).bit_length())
        if bits>32-parent.prefixlen:raise ValueError(f"Request {name} exceeds parent")
        size=1<<bits;start=int(parent.network_address);end=int(parent.broadcast_address)
        while start+size-1<=end:
            candidate=IPv4Network((start,32-bits))
            colliding=[n for n in used if n.overlaps(candidate)]
            if not colliding:break
            start=((max(int(n.broadcast_address) for n in colliding)+1+size-1)//size)*size
        else:raise ValueError(f"Insufficient contiguous space for {name}")
        used.append(candidate)
        rows.append({"name":name,"requested":hosts,"network":str(candidate),"mask":str(candidate.netmask),"gateway":str(candidate.network_address+1),"last_host":str(candidate.broadcast_address-1),"broadcast":str(candidate.broadcast_address),"spare_hosts":size-2-hosts})
    consumed=sum(n.num_addresses for n in used)
    return {"summary":f"VLSM plan for {parent}; reserved space is excluded from assignments.","rows":rows,"metrics":{"segments":len(rows),"free_addresses":parent.num_addresses-consumed,"utilization_percent":round(100*consumed/parent.num_addresses,1)},"actionable":0}
