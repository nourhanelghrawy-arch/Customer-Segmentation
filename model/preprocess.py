import pandas as pd


def prepare_input(income, spending_score, features):

    return pd.DataFrame(
        [[float(income), float(spending_score)]],
        columns=features
    )