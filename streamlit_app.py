import streamlit as st
import snowflake.connector

if "conn" not in st.session_state:
    st.title("Sign in")
    user = st.text_input("Snowflake username")
    pw = st.text_input("Password", type="password")
    if st.button("Sign in"):
        try:
            st.session_state.conn = snowflake.connector.connect(
                user=user,
                password=pw,
                account=st.secrets["SNOWFLAKE_ACCOUNT"],
                warehouse=st.secrets["SNOWFLAKE_WAREHOUSE"],
                database=st.secrets["SNOWFLAKE_DATABASE"],
            )
            st.rerun()
        except Exception as e:
            st.error(f"Login failed: {e}")
    st.stop()

pg = st.navigation([
    st.Page("forms/site_form.py", title="Site Form"),
    st.Page("forms/trial_form.py", title="Trial Form"),
    st.Page("forms/collaborator_form.py", title="Collaborator Form"),
])
pg.run()
