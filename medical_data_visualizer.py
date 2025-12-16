import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np


# Import the data
df = pd.read_csv('medical_examination.csv')

# 1) Add 'overweight' column
BMI = df['weight'] / ((df['height'] / 100) ** 2)
df['overweight'] = (BMI > 25).astype(int)

# 2) Normalize data: 0 = good, 1 = bad for 'cholesterol' and 'gluc'
df['cholesterol'] = (df['cholesterol'] > 1).astype(int)
df['gluc'] = (df['gluc'] > 1).astype(int)


def draw_cat_plot():
    # 3) Create DataFrame for cat plot using pd.melt
    df_cat = pd.melt(df, id_vars=['cardio'], value_vars=['cholesterol', 'gluc', 'smoke', 'alco', 'active', 'overweight'])

    # 4) Group and reformat the data to show counts of each feature split by cardio
    df_cat = df_cat.groupby(['cardio', 'variable', 'value']).size().reset_index(name='total')

    # 5) Draw the catplot with seaborn
    catplot = sns.catplot(
        data=df_cat,
        x='variable',
        y='total',
        hue='value',
        col='cardio',
        kind='bar'
    )

    fig = catplot.fig
    return fig


def draw_heat_map():
    # 1) Clean the data
    df_heat = df.copy()
    df_heat = df_heat[(df_heat['ap_lo'] <= df_heat['ap_hi'])]
    df_heat = df_heat[(df_heat['height'] >= df_heat['height'].quantile(0.025)) & (df_heat['height'] <= df_heat['height'].quantile(0.975))]
    df_heat = df_heat[(df_heat['weight'] >= df_heat['weight'].quantile(0.025)) & (df_heat['weight'] <= df_heat['weight'].quantile(0.975))]

    # 2) Calculate the correlation matrix
    corr = df_heat.corr()

    # 3) Generate a mask for the upper triangle
    mask = np.triu(np.ones_like(corr, dtype=bool))

    # 4) Set up the matplotlib figure
    fig, ax = plt.subplots(figsize=(12, 10))

    # 5) Draw the heatmap
    sns.heatmap(
        corr,
        mask=mask,
        annot=True,
        fmt='.1f',
        center=0,
        vmax=0.3,
        vmin=-0.1,
        square=True,
        linewidths=0.5,
        cbar_kws={"shrink": 0.5}
    )

    return fig


if __name__ == '__main__':
    # For quick manual testing
    draw_cat_plot().savefig('catplot.png')
    draw_heat_map().savefig('heatmap.png')
