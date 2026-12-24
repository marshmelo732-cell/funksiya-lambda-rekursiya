def taksi(km,tun=True):
    if tun==True:
        return ( km*2500)+6000+((km*2500)+6000)*0.2
    else:
        return km*2500+6000

print(taksi(3,tun=False))
print(taksi(3))
    
    