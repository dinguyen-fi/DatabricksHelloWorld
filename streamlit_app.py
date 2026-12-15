import streamlit as st

page = st.navigation(
    [
        st.Page("templates/hello.py", title="Hello", icon="👋"),
        st.Page("templates/plotting_demo.py", title="Plotting demo", icon="📈"),
        st.Page("templates/mapping_demo.py", title="Mapping demo", icon="🌍"),
        st.Page("templates/dataframe_demo.py", title="DataFrame demo", icon="📊"),
    ]
)
page.run()