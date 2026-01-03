import pandas as pd
data = {
    "name" : ["Fatima", "Muskan", "Samavia", "Palwasha"],
    "score" : [100, 90, 85, 91]
}

df = pd.DataFrame(data,index=["Day1", "Day2", "Day3", "Day4"])
print(df)