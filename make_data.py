# Creates a made-up retail dataset for practice (seeded, so results never change)
import numpy as np, pandas as pd
rng = np.random.default_rng(42)
n = 300
region = rng.choice(["North","South","East","West"], n, p=[.25,.35,.2,.2])
category = rng.choice(["Electronics","Clothing","Home","Books"], n, p=[.25,.3,.25,.2])
base = {"Electronics":3000,"Clothing":900,"Home":1500,"Books":350}
price = np.array([base[c] for c in category]) * rng.normal(1, .25, n).clip(.4)
qty = rng.integers(1, 6, n)
discount = rng.choice([0,5,10,15,20], n, p=[.4,.2,.2,.1,.1])
age = rng.normal(34, 10, n).clip(18, 70).round()
total = (price * qty * (1 - discount/100)).round(0)
rating = np.clip(np.round(3.2 + 0.0004*(price) - 0.02*discount + rng.normal(0, .8, n)), 1, 5)
df = pd.DataFrame(dict(order_id=range(1001,1001+n), region=region, category=category,
    quantity=qty, unit_price=price.round(0), discount_pct=discount,
    customer_age=age, rating=rating, total_amount=total))
df.loc[rng.choice(n, 18, replace=False), "customer_age"] = np.nan   # missing values
df.loc[rng.choice(n, 30, replace=False), "rating"] = np.nan
df.loc[[10, 77, 150], "total_amount"] *= 6                          # outliers
df = pd.concat([df, df.iloc[[5,50]]], ignore_index=True)           # 2 duplicate rows
df.to_csv("sales_data.csv", index=False)
