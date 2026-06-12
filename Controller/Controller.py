import streamlit as st
from View.Main_view import display_homepage
from Model.Operators_Info import r6_counters

def controller():
    all_operators = sorted(list(r6_counters.keys()))
    
    
    # Check if Streamlit has already saved a selection, otherwise set it to the first operator
    if "selected_value" not in st.session_state:
        st.session_state.selected_value = all_operators[0]

    
    current_data = r6_counters[st.session_state.selected_value]
    
    new_selection = display_homepage(all_operators, current_data)
    
    # If the user changes the operator in the dropdown, save it and reload with the correct data
    if new_selection != st.session_state.selected_value:
        st.session_state.selected_value = new_selection
        st.rerun() 

