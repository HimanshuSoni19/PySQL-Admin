import pandas as pd
import streamlit as st # type: ignore
from db_functions import(
    connect_to_db,
    get_basic_info,
    get_additional_tables
)

# SIDE BAR

st.sidebar.title("Inventory Management Dashboard")
Option = st.sidebar.radio("Select Options:",["Basic Information","Operational Tasks"])

# MAIN SPACE

st.title("Inventory and Supply Chain Dashboard")
db = connect_to_db() # call the function
cursor = db.cursor(dictionary = True) # agent

#----------------------BASIC INFORMATION PAGE-----------------------------------------

if Option == "Basic Information":
    st.header("Basic Metrics")

    # get basic information from DB
    basic_info = get_basic_info(cursor) # all results in dictionary

    # Display
    cols = st.columns(3) # created 3 columns
    keys = list(basic_info.keys()) # labels of the dictionary saved
    for i in range(3): # 0,1,2
        cols[i].metric(label = keys[i], value = basic_info[keys[i]]) # column label = result dictionary label and column value = result values
    
    cols = st.columns(3) # created 3 more columns in the second row
    keys = list(basic_info.keys())
    for i in range(3,6): # 3,4,5
        cols[i-3].metric(label = keys[i], value = basic_info[keys[i]]) # col[i-3], since the loop starts from 3 to fetch the last 3 results
        # but the column we created starts from 0 then 1,2. Thus, col 1 of second row will have 4th query result, col 2 will have 5th and so on

    st.divider()

    # get additional information tables
    tables = get_additional_tables(cursor)

    for labels, data in tables.items():
        st.header(labels)
        df = pd.DataFrame(data)
        st.dataframe(df)
        st.divider()