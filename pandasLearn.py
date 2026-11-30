import pandas as pd
import matplotlib.pyplot as plt
import sqlite3


def series():
    pop = pd.Series([5, 7, 3, 4, 9])
    pop.name = "Global something population"

    # print(pop.values)
    pop.index = ["A", "B", "C", "D", "E"]
    print(pop)
    print(pop["C"])
    print(pop.iloc[1])

    print(pop[["B", "D"]])
    print(pop.iloc[[2, 3]])


def dataframes():
    df = pd.DataFrame(
        {
            "Name": ["Aryan", "Rahul", "Priya", "Ananya", "Rohan"],
            "Age": [22, 21, 20, 22, 23],
            "Department": ["CSE", "IT", "CSE", "ECE", "CSE"],
            "Marks": [85, 78, 92, 74, 88],
            "City": ["Bhubaneswar", "Delhi", "Mumbai", "Pune", "Kolkata"],
        }
    )
    df.index = [101, 102, 103, 104, 105]
    df["CGPA"] = df["Marks"] / 10
    df["CGPA/Age"] = df["CGPA"] / df["Age"]
    print(df)
    # print(df.columns)
    # print(df.info)
    # print(df.describe())


def csvShit():
    btc = pd.read_csv("./bitcoin.csv", parse_dates=True, index_col=0)
    print(btc.head())
    # btc["Date"] = pd.to_datetime(btc["Date"])
    # print(btc.info())
    btc.plot(title="Some plot")
    plt.xlabel("Date")
    plt.ylabel("Price")
    plt.tight_layout()
    plt.savefig("bitcoin_plot.png")


def read_databases():
    conn = sqlite3.connect("./chinook.db")
    df = pd.read_sql("Select * from artists", conn, index_col="ArtistId")
    print(df)

    conn.close()


def main():
    # series()
    # dataframes()
    # csvShit()
    read_databases()


if __name__ == "__main__":
    main()
