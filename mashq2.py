def son_yegindi(n):
    if n==0:
        return 0
    return n+son_yegindi(n-1)

print(son_yegindi(30))
     