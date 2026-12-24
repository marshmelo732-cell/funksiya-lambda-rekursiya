def daraja(a,n):
    if n==1:
        return a
    else:
        return a*daraja(a,n-1)
        

print(daraja(2,3))
