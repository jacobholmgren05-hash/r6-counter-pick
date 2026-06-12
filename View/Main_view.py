import streamlit as st

def display_homepage(operators_list, counter_data=None):
    st.title("R6 Counter Pick App")
    
    # 1. User selects an operator from the dropdown menu
    selected_operator = st.selectbox("Select an operator to counter:", operators_list)
    
    # 2. If data has been received from the Controller for the selected operator:
    if counter_data:
        st.subheader(f"Counters for {selected_operator}:")
        st.write(counter_data["description"])
        
        st.write("### Recommended Operators:")
        
        counters_list = counter_data["counters"]
        
        # Create columns to display images side-by-side
        columns = st.columns(len(counters_list))
        
        # Loop through each counter and add its image to a column
        for i, counter_name in enumerate(counters_list):
            with columns[i]:
                st.write(counter_name)
                
                # Dynamic path to the image based on the counter name, e.g., "Images/Bandit.webp"
                image_path = f"Images/{counter_name}.webp"
                
                try:
                    # Load and render the image on the web page
                    st.image(image_path, width=100)
                except:
                    # Fallback text if the image file is missing or corrupted
                    st.caption("(Image missing)")
                    
    return selected_operator