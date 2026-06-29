import pandas as pd


def load_data(file):
    """
    Load the CSV file and convert the date column to datetime.
    """
    df = pd.read_csv(file)
    df["date"] = pd.to_datetime(df["date"])
    return df


def categorize(description):
    """
    Categorize a transaction based on keywords in its description.
    """
    description = description.lower()

    if "swiggy" in description or "restaurant" in description or "coffee" in description:
        return "Food"
    elif "bus" in description or "uber" in description:
        return "Transport"
    elif "amazon" in description:
        return "Shopping"
    elif "salary" in description:
        return "Income"
    elif "movie" in description:
        return "Entertainment"
    else:
        return "Other"
    