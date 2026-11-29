import random
names =["kenneth", "pius","simon","dorren","innocent","aloysius","moinca","andrew"]
winners=random.sample(names,5) # sample other than choice never picks a name twice


for position , name in enumerate(winners,1):
    print(f"{position} : {name}")