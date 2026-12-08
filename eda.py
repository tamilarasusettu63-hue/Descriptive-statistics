import pandas as pd, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import io

df = pd.read_csv("sales_data.csv")
out = []
def say(t=""): out.append(str(t)); print(t)

# 1. Data profile
say("=== 1. DATA PROFILE ===")
say(f"Rows: {df.shape[0]}   Columns: {df.shape[1]}")
say(f"Duplicate rows: {df.duplicated().sum()}")
say("\nColumn types:"); say(df.dtypes.to_string())
miss = df.isna().sum(); pct = (miss/len(df)*100).round(1)
say("\nMissing values:"); say(pd.DataFrame({"missing":miss,"percent":pct})[miss>0].to_string())

# 2. Summary statistics
say("\n=== 2. SUMMARY STATISTICS ===")
num = ["quantity","unit_price","discount_pct","customer_age","rating","total_amount"]
desc = df[num].agg(["mean","median","min","max"]).round(1).T
say(desc.to_string())

# 3. Outliers (IQR rule)
say("\n=== 3. OUTLIERS in total_amount (IQR rule) ===")
q1,q3 = df.total_amount.quantile([.25,.75]); iqr=q3-q1; hi=q3+1.5*iqr
outl = df[df.total_amount>hi]
say(f"Upper limit: {hi:.0f}   Outliers found: {len(outl)}")
say(outl[["order_id","category","quantity","total_amount"]].sort_values("total_amount",ascending=False).head(5).to_string(index=False))

# 4. Relationships
say("\n=== 4. RELATIONSHIPS ===")
clean = df[df.total_amount<=hi]
say("Average total_amount by category (outliers removed):")
say(clean.groupby("category").total_amount.mean().round(0).sort_values(ascending=False).to_string())
say("\nCross-tab: region x category (order counts):")
ct = pd.crosstab(df.region, df.category); say(ct.to_string())
say(f"\nCorrelation unit_price vs total_amount: {clean.unit_price.corr(clean.total_amount):.2f}")
say(f"Correlation discount_pct vs rating: {df.discount_pct.corr(df.rating):.2f}")
open("eda_results.txt","w").write("\n".join(out))

# ---- charts ----
plt.rcParams.update({"font.size":11,"axes.spines.top":False,"axes.spines.right":False})
fig,ax=plt.subplots(figsize=(7,4.2)); ax.hist(df.total_amount,bins=30,color="#38BDF8",edgecolor="white")
ax.set_title("Distribution of total_amount (right-skewed)"); ax.set_xlabel("Total amount (INR)"); ax.set_ylabel("Orders")
fig.tight_layout(); fig.savefig("charts/01_histogram.png",dpi=130); plt.close()

fig,ax=plt.subplots(figsize=(7,4.2))
cats=sorted(df.category.unique()); ax.boxplot([df[df.category==c].total_amount for c in cats],tick_labels=cats,patch_artist=True,
  boxprops=dict(facecolor="#BAE6FD"),medianprops=dict(color="#0F172A"))
ax.set_yscale("log"); ax.set_title("Box plot: total_amount by category (log scale, dots = outliers)"); ax.set_ylabel("Total amount (INR, log)")
fig.tight_layout(); fig.savefig("charts/02_boxplot.png",dpi=130); plt.close()

fig,ax=plt.subplots(figsize=(7,4.2)); ax.scatter(clean.unit_price,clean.total_amount,s=14,alpha=.6,color="#22C55E")
ax.set_title("Scatter: unit_price vs total_amount"); ax.set_xlabel("Unit price (INR)"); ax.set_ylabel("Total amount (INR)")
fig.tight_layout(); fig.savefig("charts/03_scatter.png",dpi=130); plt.close()

fig,ax=plt.subplots(figsize=(7,4.2)); im=ax.imshow(ct.values,cmap="Blues")
ax.set_xticks(range(len(ct.columns)),ct.columns); ax.set_yticks(range(len(ct.index)),ct.index)
for i in range(ct.shape[0]):
    for j in range(ct.shape[1]): ax.text(j,i,ct.values[i,j],ha="center",va="center",color="white" if ct.values[i,j]>=24 else "black")
ax.set_title("Cross-tab: region x category (order counts)"); fig.tight_layout(); fig.savefig("charts/04_crosstab.png",dpi=130); plt.close()

fig,ax=plt.subplots(figsize=(7,4.2)); m=miss[miss>0]
ax.barh(m.index,pct[miss>0],color="#F59E0B"); ax.set_xlabel("% missing"); ax.set_title("Missing values by column")
fig.tight_layout(); fig.savefig("charts/05_missing_values.png",dpi=130); plt.close()
