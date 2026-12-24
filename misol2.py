
def hisob(ball):
    return round(sum(ball)/len(ball),1)




jurnal={
    "Ali":[5,4,5],
    "Aziza":[5,5,5],
    "Vali":[3,4,3],
}

for i,ball in jurnal.items():
    orta=hisob(ball)
    if orta>4.5:
        print(i,orta,"-Malades")
    else:
        print(i,orta,"Yasha")
