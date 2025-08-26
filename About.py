import streamlit as st

def tampilkan_tentang():
    st.title("**Muhammad Faris Alqodri**")
    
    img_url = "https://github.com/Farzt12/Git-hub/blob/8c28fcc717279b5bd8787161c3bb355c20b48aa9/Foto%20sebenarnya.jpg"
    img_url = "https://raw.githubusercontent.com/Farzt12/Git-hub/8c28fcc717279b5bd8787161c3bb355c20b48aa9/Foto%20sebenarnya.jpg"

    col1, col2 = st.columns([2, 1])

    with col1:
        st.markdown("""
            ## Fresh graduate from **Bangka Belitung University** with a Bachelor's degree in **Aquatic Resource Management**.  
            I have experience in research, scientific diving, data science, executive leadership, field research,  
            project management, and resource management.  

            I made a career transition through the **Data Scientist program at Dibimbing** to pursue my strong interest  
            in data analytics, business intelligence, and technology.  

            My skills include **Python**, **JavaScript**, **SQL**, **Power BI**, **data analysis**, **statistics**, and **business strategy**.  
            I am committed to continuous learning, applying my technical skills in real-world scenarios,  
            and contributing value to the industry through actionable insights and data-driven decision-making.

            ---

            ### **Education**
            **Data Scientist**  
            Dibimbing (Feb 2025 – Aug 2025)  

            **B.Sc. – Aquatic Resource Management**  
            Bangka Belitung University (Aug 2019 – Jan 2024)  

            ---

            ### **Project Experience**
            **Assessor of Rehabilitation**  
            BPDASHL, Pangkal Pinang (July – Dec 2023)  

            **Undergraduate Research – Bangka Belitung University**  
            “Efforts to Manage the Tanjung Labu Village Conservation Area on Lepar Island with  
            a Coral Reef Ecosystem Study Approach” (Oct 2023)  

            **Supervisor**  
            PT. Pasti Bangun Jaya (July 2022 – Nov 2023)  
        """)

    with col2:
        st.markdown(
            """
            <style>
                .profile-pic {
                    border-radius: 50%;
                    width: 200px;
                    height: 200px;
                    object-fit: cover;
                    border: 3px solid #4CAF50;
                }
            </style>
            """,
            unsafe_allow_html=True
        )

        st.markdown(
            f"""
            <img class="profile-pic" src="{img_url}">
            """,
            unsafe_allow_html=True
        )

