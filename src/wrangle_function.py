
import pandas as pd
import numpy as np

def wrangle(path):

    # load data set
    df = pd.read_csv(path)

    # Handling duplicated rows
    df.drop_duplicates(inplace=True)


    # handling different formats for same values at categorical columns
    cat_columns = df.select_dtypes(include="str").columns.tolist()
    for cal in cat_columns:
        df[cal] = df[cal].str.strip().str.title()


    # handling `age` column
    df['age'] = df['age'].replace({
        "Twenty": '20',
        "??": np.nan,
        "nan": np.nan
    })

    df['age'] = pd.to_numeric(df['age'], errors='coerce')
    df.loc[
        (df['age'] > 100) | (df['age'] <= 0),
        'age'
    ] = np.nan

    df['age'] = df['age'].fillna(df['age'].mean())

    #-----------------------------------------------------------------
    # handling `salary_usd` column
    df["salary_original"] = df["salary_usd"].copy()

    df["salary_usd"] = (
        df["salary_usd"]
        .astype("string")
        .str.replace("$", "", regex=False)
        .str.replace(",", "", regex=False)
        .str.strip()
    )

    df['salary_usd'] = pd.to_numeric(
        df['salary_usd'],
        errors='coerce'
    )

    # Outlier Checks for `salary_usd` column.
    #[1]
    Q1 = df["salary_usd"].quantile(0.25)
    Q3 = df["salary_usd"].quantile(0.75)
    IQR = Q3 - Q1

    upper_bound = Q3 + 1.5 * IQR

    # Classify salary quality -- add new column -- for explain status
    df["salary_status"] = "Valid"

    df.loc[
        df["salary_usd"].isna(),
        "salary_status"
    ] = "Missing or Invalid Format"

    df.loc[
        df["salary_usd"] <= 0,
        "salary_status"
    ] = "Invalid Non-positive Value"

    df.loc[
        df["salary_usd"] > upper_bound,
        "salary_status"
    ] = "Needs Investigation"

    #[2] -- handle outlier in original column `salary_usd`
    df.loc[
        df["salary_status"] != "Valid",
        "salary_usd"
    ] = np.nan

    #----------------------------------------------------------

    # Handling `city` column
    df['city'] = df['city'].replace({
        'Alex': 'Alexandria',
        "": np.nan
    })
    df['city'] = df['city'].fillna('Unknown')

    # Handling `department` column
    df['department'] = df['department'].replace(
        "", np.nan
    ).fillna('Unknown')

    df["department"] = df["department"].replace({
        "Hr": "HR",
        "It": "IT"
    })

    #-------------------------------------------------------------------
    # Handle different formats at `join_date`
    date = df['join_date'].astype(str).str.replace(
        r'[/.]', '-', regex=True
    )

    year_first = date.str.match(r'^\d{4}-')

    result = pd.Series(
        pd.NaT,
        index=df.index,
        dtype='datetime64[ns]'
    )

    result.loc[year_first] = pd.to_datetime(
        date.loc[year_first],
        format='%Y-%m-%d',
        errors='coerce'
    )

    result.loc[~year_first] = pd.to_datetime(
        date.loc[~year_first],
        format='%d-%m-%Y',
        errors='coerce'
    )

    df['join_date'] = result

    # -- add new column -- for explain status.
    df["join_date_status"] = np.where(
        df["join_date"].isna(),
        "Unknown",
        "Available"
    )

    #-----------------------------------------------------------

    # Handling misleading values at `performance_score`
    #[1] -- add new column --
    df["performance_original"] = df["performance_score"].copy()

    df['performance_score'] = pd.to_numeric(
        df['performance_score'],
        errors='coerce'
    )

    # Detect statistical outliers using IQR
    Q1 = df["performance_score"].quantile(0.25)
    Q3 = df["performance_score"].quantile(0.75)
    IQR = Q3 - Q1

    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    df["performance_status"] = "Valid"

    df.loc[
        df["performance_score"].isna(),
        "performance_status"
    ] = "Missing or Invalid Format"

    df.loc[
        df["performance_score"] < 0,
        "performance_status"
    ] = "Needs Investigation - Negative Value"

    df.loc[
        df["performance_score"] > upper_bound,
        "performance_status"
    ] = "Statistical Outlier - Needs Review"

    #-----------------------------------------------------------

    # Handel `is_active` column
    df["is_active"] = (
        df["is_active"]
        .astype("string")
        .str.strip()
    )

    df['is_active'] = df['is_active'].replace({
        'True': 'Yes',
        'False': 'No',
        '1': 'Yes',
        '0': 'No',
        "": pd.NA
    })

    # Handle Missing values on categorical column ['full_name', 'is_active']
    df[['full_name', 'is_active']] = (
        df[['full_name', 'is_active']]
        .replace("", pd.NA)
        .fillna('Unknown')
    )

    return df


path = r"D:\2-NTI\M5. Data Perparation\project python\employees_dataset.csv"

d = wrangle(path)
d.info()
