import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress
import numpy as np


def draw_plot():
    # Import the data
    df = pd.read_csv('epa-sea-level.csv')

    # Create scatter plot
    fig, ax = plt.subplots()

    ax.scatter(
        df['Year'],
        df['CSIRO Adjusted Sea Level']
    )

    # Calculate first line of best fit using all data
    slope, intercept, r_value, p_value, std_err = linregress(
        df['Year'],
        df['CSIRO Adjusted Sea Level']
    )

    # Generate years from 1880 to 2050
    years = np.arange(1880, 2051)

    # Plot first line of best fit
    ax.plot(
        years,
        intercept + slope * years,
        color='red'
    )

    # Get data from year 2000 onwards
    recent_df = df[df['Year'] >= 2000]

    # Calculate second line of best fit
    slope_recent, intercept_recent, r_value, p_value, std_err = linregress(
        recent_df['Year'],
        recent_df['CSIRO Adjusted Sea Level']
    )

    # Generate years from 2000 to 2050
    recent_years = np.arange(2000, 2051)

    # Plot second line of best fit
    ax.plot(
        recent_years,
        intercept_recent + slope_recent * recent_years,
        color='green'
    )

    # Set chart title and labels
    ax.set_title('Rise in Sea Level')
    ax.set_xlabel('Year')
    ax.set_ylabel('Sea Level (inches)')

    # Save the figure
    fig.savefig('sea_level_plot.png')

    # Return axes for the tests
    return ax