import streamlit as st
from medical_data import (
    MEDICAL_DATA,
    get_all_symptoms,
    analyze_symptoms,
    get_overall_risk
)

st.set_page_config(
    page_title="Symptom Risk Assessment",
    layout="wide"
)

# Custom Styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1E88E5;
        text-align: center;
        margin-bottom: 1rem;
    }
    .risk-high {
        color: #F44336;
        font-weight: bold;
    }
    .risk-medium {
        color: #FFC107;
        font-weight: bold;
    }
    .risk-low {
        color: #4CAF50;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

def main():
    st.title("Symptom Risk Assessment System")
    st.markdown("Medical Screening Tool | Capstone Project 2026")
    st.markdown("---")
    
    st.warning("""
    MEDICAL DISCLAIMER: This tool is for educational purposes and does not provide medical diagnoses.
    Consult a healthcare professional for medical advice. In case of emergency, contact emergency services.
    """)
    
    left_col, right_col = st.columns([2, 1])
    
    with left_col:
        st.header("Symptom Selection")
        st.write("Select all symptoms that apply:")
        
        all_options = get_all_symptoms()
        selected = st.multiselect(
            "Symptoms:",
            options=all_options
        )
        
        st.write(f"Symptoms selected: {len(selected)}")
        
        btn_col1, btn_col2 = st.columns(2)
        with btn_col1:
            analyze_clicked = st.button("Analyze Symptoms", type="primary")
        with btn_col2:
            if st.button("Clear All"):
                st.rerun()
    
    with right_col:
        st.header("Process")
        st.markdown("""
        1. Select symptoms from the list.
        2. Run the analysis.
        3. Review matches and risk levels.
        
        Risk Levels:
        - High: Urgent attention required.
        - Medium: Schedule a professional consultation.
        - Low: Monitor symptoms.
        """)
        
        num_conditions = len(MEDICAL_DATA['conditions'])
        st.info(f"Knowledge base: {num_conditions} conditions")

    if analyze_clicked:
        if not selected:
            st.error("Please select at least one symptom.")
        else:
            st.markdown("---")
            st.header("Analysis Results")
            
            results = analyze_symptoms(selected)
            
            if not results:
                st.info("No matching conditions found. Please consult a provider.")
            else:
                risk = get_overall_risk(results)
                
                if risk == "High":
                    st.error(f"Overall Risk Level: {risk.upper()} - Seek medical attention.")
                elif risk == "Medium":
                    st.warning(f"Overall Risk Level: {risk.upper()} - Schedule an appointment.")
                else:
                    st.success(f"Overall Risk Level: {risk.upper()} - Monitor at home.")
                
                st.subheader("Condition Details")
                for i, res in enumerate(results):
                    cond = res["condition"]
                    conf = res["confidence"]
                    match_list = res["matched_symptoms"]
                    
                    with st.container():
                        st.markdown(f"### {i+1}. {cond['name']}")
                        
                        c1, c2 = st.columns([2, 1])
                        with c1:
                            st.write(f"**Description:** {cond['description']}")
                            st.write("**Matched Symptoms:**")
                            for s in match_list:
                                st.write(f"- {s}")
                        
                        with c2:
                            st.write(f"**Risk Level:** {cond['risk_level']}")
                            st.metric("Confidence", f"{conf}%")
                            st.progress(conf / 100)
                        
                        st.info(f"**Recommendation:** {cond['recommendation']}")
                        st.markdown("---")
                
                st.error("Final Notice: This is not a diagnosis. Consult a doctor for treatment.")

    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #666;">
        <p>Symptom Risk Assessment System | 12th Grade Capstone Project</p>
        <p>Mohamed Naizam & Ayyapa Ajay | 2026</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()