import pandas as pd

data = {
  "calories": [420, 380, 390],
  "duration": [50, 40, 45],
  "duration2": [50, 40, 45]
}

df = pd.DataFrame(data, index = ["day1", "day2", "day3"])
# 通过 .loc[] 访问
print(df.loc[:, 'duration'])

# 通过 .iloc[] 访问
print(df.iloc[ 1])
print(df)
df_reset = df.reset_index(drop=True)
df_dropped = df.set_index("duration")
print(df_reset)
print(df_dropped)