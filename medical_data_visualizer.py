# import pandas as pd
# import seaborn as sns
# import matplotlib.pyplot as plt
# import numpy as np

# # 1
# df = None

# # 2
# df['overweight'] = None

# # 3


# # 4
# def draw_cat_plot():
#     # 5
#     df_cat = None


#     # 6
#     df_cat = None
    

#     # 7



#     # 8
#     fig = None


#     # 9
#     fig.savefig('catplot.png')
#     return fig


# # 10
# def draw_heat_map():
#     # 11
#     df_heat = None

#     # 12
#     corr = None

#     # 13
#     mask = None



#     # 14
#     fig, ax = None

#     # 15



#     # 16
#     fig.savefig('heatmap.png')
#     return fig
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# 1. Import the data
df = pd.read_csv("medical_examination.csv")

# 2. Add 'overweight' column
df["overweight"] = (
    df["weight"] / ((df["height"] / 100) ** 2) > 25
).astype(int)

# 3. Normalize cholesterol and gluc
df["cholesterol"] = (df["cholesterol"] > 1).astype(int)
df["gluc"] = (df["gluc"] > 1).astype(int)


# 4. Draw Categorical Plot
def draw_cat_plot():

    # 5. Create DataFrame for cat plot
    df_cat = pd.melt(
        df,
        id_vars=["cardio"],
        value_vars=[
            "cholesterol",
            "gluc",
            "smoke",
            "alco",
            "active",
            "overweight",
        ],
    )

    # 6. Group and count
    df_cat = (
        df_cat.groupby(["cardio", "variable", "value"])
        .size()
        .reset_index(name="total")
    )

    # 7. Draw the catplot
    g = sns.catplot(
        data=df_cat,
        x="variable",
        y="total",
        hue="value",
        col="cardio",
        kind="bar",
        height=5,
        aspect=1,
    )

    g.set_axis_labels("variable", "total")

    # 8. Get figure
    fig = g.fig

    # 9. Save
    fig.savefig("catplot.png")

    return fig


# 10. Draw Heat Map
def draw_heat_map():

    # 11. Clean the data
    df_heat = df[
        (df["ap_lo"] <= df["ap_hi"])
        & (df["height"] >= df["height"].quantile(0.025))
        & (df["height"] <= df["height"].quantile(0.975))
        & (df["weight"] >= df["weight"].quantile(0.025))
        & (df["weight"] <= df["weight"].quantile(0.975))
    ]

    # 12. Correlation matrix
    corr = df_heat.corr()

    # 13. Mask
    mask = np.triu(np.ones_like(corr, dtype=bool))

    # 14. Figure
    fig, ax = plt.subplots(figsize=(12, 10))

    # 15. Heatmap
    sns.heatmap(
        corr,
        mask=mask,
        annot=True,
        fmt=".1f",
        linewidths=0.5,
        square=True,
        cbar_kws={"shrink": 0.5},
        ax=ax,
    )

    # 16. Save
    fig.savefig("heatmap.png")

    return fig