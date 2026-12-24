def juftmi(son):
    return son%2==0


def juft_sonlar(gacha):
    natija=[]
    for x in range (1,gacha+1):
        if juftmi(x):
            natija.append(x)
        return natija


print("test: ",juft_sonlar(10))