
def jami(son):
    return sum(son)




sotuvlar = {
    "Non": [40, 55, 60],
    "Sut": [20, 25, 30],
    "Choy": [10, 15, 12],
}

for i ,son in sotuvlar.items():
    print(i,jami(son))