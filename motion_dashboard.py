import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect("motion_data.db")
df = pd.read_sql("SELECT * FROM motion_sensor", conn)

plt.figure()
plt.step(df["time"], df["motion"], where="post")
plt.title("Motion Detection Over Time")
plt.xlabel("Time")
plt.ylabel("Motion (0 = No, 1 = Yes)")
plt.yticks([0, 1])
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
