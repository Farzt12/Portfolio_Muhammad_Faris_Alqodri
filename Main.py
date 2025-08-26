import streamlit as st
from streamlit_option_menu import option_menu
from streamlit_clickable_images import clickable_images

# 2. horizontal menu
selected2 = option_menu(None, ["Home", "About Me", "Project", "Machine Learning", "Contact"], 
    icons=['house', "people", "list-task", 'gear'], 
    menu_icon="cast", default_index=0, orientation="horizontal")
selected2

if selected2 == "Home":
    st.title("ANALYSIS OF CREDIT CARD APPLICATION APPROVAL RATES")
    
    st.markdown("""
## 📌 Context
# The dataset contains applications submitted by customers for credit card loans, including both new and existing customers to date.
                
## 📌 Problem Statement
How can we determine which applicants are eligible for approval and which should be declined, based on credit card application data?

## 📌 Objective
To develop a predictive and analytical system that assists financial institutions in determining whether a customer’s credit card application should be approved or rejected, based on demographic and financial information.

## 📌 Additional Objectives (Future Development)
1. **Identify** the key factors influencing approval decisions.  
2. **Provide** actionable insights to support policy-making for application approvals or rejections.
""")

elif selected2 == "Contact":
    import Contact
    Contact.tampilkan_kontak()
elif selected2 == "About Me":
    import About
    About.tampilkan_tentang()
elif selected2 == "Project":
    import Project
    Project.tampilkan()
elif selected2 == "Machine Learning":
    import Machine
    Machine.kerjakan()