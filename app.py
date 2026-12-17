import argparse, ipaddress, math

def plan(network, requirements):
    base=ipaddress.ip_network(network, strict=True)
    if base.version!=4: raise ValueError('IPv4 only')
    cursor=int(base.network_address); result=[]
    for hosts in sorted(requirements,reverse=True):
        if hosts<1: raise ValueError('Host count must be positive')
        bits=max(2,math.ceil(math.log2(hosts+2))); size=2**bits
        cursor=((cursor+size-1)//size)*size
        if cursor+size-1>int(base.broadcast_address): raise ValueError('Not enough address space')
        net=ipaddress.ip_network((cursor,32-bits)); result.append((hosts,str(net),str(net.network_address+1),str(net.broadcast_address-1)))
        cursor+=size
    return result
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('network');p.add_argument('hosts',nargs='+',type=int);a=p.parse_args()
    print('Hosts | Network | First host | Last host')
    for row in plan(a.network,a.hosts): print(' | '.join(map(str,row)))
