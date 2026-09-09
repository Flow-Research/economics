import pandas as pd

#set colours

#load data
def load_data():
    df = pd.read_csv("data\contributions.csv")
    df.columns = (
        df.columns.str.strip().str.lower().str.replace(" ", "_")
    )

    return df

from sqlalchemy import create_engine
DB_PATH = 'flow.db'
# create db

def get_engine():
    engine = create_engine(f"sqlite:///{DB_PATH}")
    df = load_data()
    df.to_sql("contributions", engine, if_exists="replace", index=False)

    return engine


