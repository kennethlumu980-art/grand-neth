import pandas as pd
import matplotlib.pyplot as plt
df=pd.DataFrame({
    "student":["A","B","C","A","B","C"],
    "SUBJECT":["Math","Math","Math","Code","Code","Code"],
    "SCORE":[70,99,78,89,90,78],
})

average=df.groupby("SUBJECT")["SCORE"].mean()
print(average)

average.plot(kind="bar")
plt.ylabel("Average Score")
plt.title("Average per subject")
plt.tight_layout()
plt.savefig("averages.png")
print("check for your graph in ./averages.py")
