import streamlit as st
import pandas as pd
from db_utils import create_database
from agent import get_llm, generate_sql
from sqlalchemy import text

st.title("🧠 Query App (Answer + SQL)")

file = st.file_uploader("Upload CSV", type=["csv"])

if file:
    engine, df = create_database(file)

    st.dataframe(df.head())

    llm = get_llm()

    question = st.text_input("Ask question")

    if question:
        sql = generate_sql(llm, question, list(df.columns))

        st.subheader("SQL Query")
        st.code(sql)

        try:
            with engine.connect() as conn:
                result = conn.execute(text(sql))
                rows = result.fetchall()
                cols = result.keys()

            result_df = pd.DataFrame(rows, columns=cols)

            st.subheader("Answer")
            st.dataframe(result_df)

        except Exception as e:
            st.error(e)