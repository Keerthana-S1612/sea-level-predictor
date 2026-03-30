import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress
import numpy as np

def draw_plot():
    # Import data
    df = pd.read_csv("epa-sea-level.csv")

    # Scatter plot
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'])

    # Line of best fit (all data)
    res = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    
    years_extended = np.arange(df['Year'].min(), 2051)
    line = res.slope * years_extended + res.intercept
    
    plt.plot(years_extended, line, 'r', label='Fit: 1880-present')

    # Line of best fit (from 2000)
    df_2000 = df[df['Year'] >= 2000]
    res2 = linregress(df_2000['Year'], df_2000['CSIRO Adjusted Sea Level'])
    
    years_2000 = np.arange(2000, 2051)
    line2 = res2.slope * years_2000 + res2.intercept
    
    plt.plot(years_2000, line2, 'g', label='Fit: 2000-present')

    # Labels & title
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')

    plt.legend()

    # Save & return
    plt.savefig('sea_level_plot.png')
    return plt.gca()
