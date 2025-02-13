import datetime as dt
import pandas_datareader as pdr
import matplotlib.pyplot as plt
from matplotlib import style


def get_requirements():
    print("Data Analysis 1")
    print("\n1. Create a program to gather data and display for analysis."
          + "\n2. Create at least three functions that are called by the program."
          + "\n\ta. main(): calls at least two other functions."
          + "\n\tb. get_requirements(): displays the program requirements."
          + "\n\tc. data_analysis_1(): displays the following data.")

def data_analysis_1():
    start = dt.datetime(2010, 1, 1)
    end = dt.datetime.now()

    df = pdr.DataReader(["DJIA", "SP500"], "fred", start, end)

    print("\nPrint number of records: ")
    print(len(df))

    print("\nPrint columns: ")
    print(df.columns)

    print("\nPrint Data Frame: ")
    print(df)

    print("\nPrint first five lines: ")
    print(df.head(5))

    print("\nPrint last five lines: ")
    print(df.tail(5))

    print("\nPrint first 2 lines: ")
    print(df.head(2))

    print("\nPrint last 2 lines: ")
    print(df.tail(2))

    style.use('ggplot')

    df['DJIA'].plot()
    df['SP500'].plot()
    plt.legend()
    plt.show()