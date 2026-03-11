import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Sprint": [1,2,3,4],
    "Velocity": [20,25,30,28]
}

df = pd.DataFrame(data)

print("Sprint Velocity")
print(df)

plt.plot(df["Sprint"], df["Velocity"])
plt.title("Team Velocity")
plt.xlabel("Sprint")
plt.ylabel("Velocity")
plt.show()
