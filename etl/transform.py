def transform_posts(df):
    df = df[["userId", "id", "title"]]

    df = df.rename(columns={
        "userId": "customer_id",
        "id": "post_id"
    })

    return df
