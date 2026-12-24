kitob={
    "Olim":"+998456783423",
    "Ali":"+78983298953",
    "Nina":"+546446788"
}

ls=sorted(kitob.items(),key=lambda x:len(x[0]),reverse=True)

print(ls)