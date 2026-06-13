import seaborn as sns
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import scipy.stats as stats

sns.set_theme(style="whitegrid")

df = sns.load_dataset("penguins")
df = df.dropna()
print(f"The shape of the set: {df.shape}")

df = sns.load_dataset("penguins")

print(df.head(8))
print(df.info())

print(df.isnull().sum())
print(df["species"].value_counts())
df = df.dropna()

print(df.describe().round(2))

cols = ["body_mass_g","bill_length_mm","bill_depth_mm","flipper_length_mm"]

summary = df.groupby("species")[cols].agg(
    ["mean","median","std"]).round(2)
print(summary)


cv = df.groupby("species")["body_mass_g"].agg(
    lambda x: (x.std() / x.mean() * 100).round(2))
print("KV (%):", cv)


sns.histplot(df["flipper_length_mm"], bins=20, kde=True)
plt.show()


sns.histplot(df, x="flipper_length_mm", hue="species", kde=True)
plt.show()

fig, axes = plt.subplots(2, 2, figsize=(12, 8))
mjere = ["bill_length_mm","bill_depth_mm",
         "flipper_length_mm","body_mass_g"]

for ax, col in zip(axes.flat, mjere):
    sns.violinplot(data=df, x="species", y=col, ax=ax)
    ax.set_title(col.replace("_", " "))

plt.suptitle("Penguin measurements by species")
plt.tight_layout()
plt.show()

r, p = stats.pearsonr(
    df["flipper_length_mm"], df["body_mass_g"])
print(f"r = {r:.3f}, p = {p:.4f}")


fig, ax = plt.subplots(figsize=(7, 5))
sns.regplot(data=df, x="flipper_length_mm",
            y="body_mass_g", ax=ax, scatter=False, color="gray")
sns.scatterplot(data=df, x="flipper_length_mm",
                y="body_mass_g", hue="species", ax=ax)


corr = df.corr(numeric_only=True)
sns.heatmap(corr, annot=True, cmap="coolwarm", vmin=-1, vmax=1)

sns.pairplot(df, hue="species", diag_kind="kde")

adelie = df[df["species"]=="Adelie"]["flipper_length_mm"]
chinstrap = df[df["species"]=="Chinstrap"]["flipper_length_mm"]

t, p = stats.ttest_ind(adelie, chinstrap)
print(f"t = {t:.3f}, p = {p:.4f}")


zajednicki = np.sqrt((adelie.std()**2 + chinstrap.std()**2) / 2)
d = (adelie.mean() - chinstrap.mean()) / zajednicki
print(f"Cohenov d = {d:.3f}")

sns.barplot(data=df, x="species", y="flipper_length_mm", capsize=0.1)
plt.title("Average fin length by species (95% CI)")
plt.show()