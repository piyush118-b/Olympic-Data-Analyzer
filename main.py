import pandas as pd
import numpy as np
def load_preprocess():
    df = pd.read_csv('athlete_events.csv')
    region_df = pd.read_csv('noc_regions.csv')

    df = df[df['Season'] == 'Summer']
    df = df.merge(region_df, on='NOC', how='left')
    df.drop_duplicates(inplace=True)

    medal_dummies = pd.get_dummies(df['Medal']).astype(int)
    df = pd.concat([df, medal_dummies], axis=1)

    return df