import streamlit as st

pg = st.navigation([
    st.Page("forms/site_form.py", title="Site Form"),
    st.Page("forms/trial_form.py", title="Trial Form"),
    st.Page("forms/collaborator_form.py", title="Collaborator Form"),
])
pg.run()
