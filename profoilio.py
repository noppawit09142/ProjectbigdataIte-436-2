import streamlit as st

# ตั้งค่าเพจ
st.set_page_config(page_title="Noppawit's Portfolio", page_icon="💻", layout="wide")

# ================= HEADER =================
st.title("💻 Noppawit Chairot 's Portfolio")
st.write("สวัสดีครับ ผม นาย นพวิชญ์ ไชยรต นี่คือ Portfolio ของผมที่สร้างด้วย **Streamlit** ✨")
st.image("image/prof.png", width=150)

# ================= ABOUT ME =================
st.header("👤 เกี่ยวกับฉัน")
st.write(
    """
    - 🎓 การศึกษา:  Highschool - Accounting
                    high vocational certificate - IT Support
                    BNCC Collage 2019 - 2023
                    Thai-Nichi Institute of Technology 2024 - Current
    - 💼 ประสบการณ์ทำงาน:   2021 - Revenue Department Region 17 - Assistant Supplies Department
                            2023 - Nation TV - IT Support
                            
                        
    - 🛠️ ทักษะหลัก: Python, Streamlit, Data Visualization, SQL, Machine Learning  
    - 🎯 ความสนใจ: การวิเคราะห์ข้อมูล, Dashboard, AI  ,IT Support
    """
)

# ================= PROJECTS =================
st.header("📂 โปรเจกต์ที่เคยทำ")

col1, col2 = st.columns(2)

with col1:
    st.subheader("📊 YouTube Data Analysis")
    st.image("image/datap/datap2.png", caption="Data Visualization Project", use_container_width=True)
    st.write(
        """
        วิเคราะห์ข้อมูลยอดวิว YouTube  
        - ใช้ Pandas + Matplotlib + Streamlit  
        - หา Insight จากพฤติกรรมผู้ชมไทย  
        """
    )
    st.markdown("[🔗 ดูรายละเอียด](https://github.com/)")
 

with col2:
    st.subheader("🤖 Machine Learning Model")
    st.image("image/datap/datap3.png", caption="ML Classification Project", use_container_width=True)
    st.write(
        """
        โมเดลทำนายผลลัพธ์ด้วย Machine Learning  
        - ใช้ Scikit-learn  
        - Accuracy ~90%  
        """
    )
    st.markdown("[🔗 ดูรายละเอียด](https://github.com/)")

# ================= CONTACT =================
st.header("📬 ติดต่อ")
st.write(
    """
    - 📧 Email: 2413110665@tni.ac.th  
    - 🌐 Website: [Noppawit-portfolio.com](https://www.canva.com/design/DAFoNk0bNRU/h6sVoZXYnX31PMSHOE1F0g/edit)    
    - 🐙 GitHub: [github.com/Noppawit](https://github.com/noppawit09142)  
    """
)
