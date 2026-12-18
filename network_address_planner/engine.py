from ipaddress import IPv4Network, IPv4Address, summarize_address_range


def free_networks(parent, occupied):
    """Represent unused address intervals as aligned, non-overlapping CIDRs."""
    first = int(parent.network_address)
    for network in sorted(occupied):
        before = int(network.network_address) - 1
        if first <= before:
            yield from summarize_address_range(IPv4Address(first), IPv4Address(before))
        first = int(network.broadcast_address) + 1
    last = int(parent.broadcast_address)
    if first <= last:
        yield from summarize_address_range(IPv4Address(first), IPv4Address(last))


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
    available = list(free_networks(parent, used))
    largest = max(available, key=lambda net: net.num_addresses, default=None)
    return {
        "summary": f"VLSM plan for {parent}, with reserved space excluded from assignments.",
        "rows": rows,
        "free_subnets": [str(net) for net in available],
        "metrics": {
            "segments": len(rows),
            "free_addresses": parent.num_addresses - consumed,
            "utilization_percent": round(100 * consumed / parent.num_addresses, 1),
            "free_blocks": len(available),
            "largest_free_block": str(largest) if largest is not None else None,
            "largest_free_lan_hosts": max(0, largest.num_addresses - 2) if largest else 0,
        },
        "actionable": 0,
    }
