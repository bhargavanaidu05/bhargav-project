l=[1,1,1,2,6,4,8,9,3,3]
freqcount=dict()
for i in l:
    if i in freqcount:
        freqcount[i]+=1
    else:
        freqcount[i]=1
print(freqcount)