# ============================================
# medical_data.py
# Medical Knowledge Base for Symptom Assessment
# AI Symptom Risk Assessment System
# 12th Grade Capstone Project
# ============================================

# This dictionary stores all medical conditions
# Each condition has symptoms with weights (importance scores)

MEDICAL_DATA = {
    "conditions": [
        {
            "id": 1,
            "name": "Influenza (Flu)",
            "description": "A viral respiratory infection involving the nose, throat, and lungs.",
            "risk_level": "Medium",
            "symptoms": [
                {"name": "Fever", "weight": 8},
                {"name": "Headache", "weight": 5},
                {"name": "Fatigue", "weight": 6},
                {"name": "Body aches", "weight": 9},
                {"name": "Cough", "weight": 6},
                {"name": "Chills", "weight": 7}
            ],
            "recommendation": "Schedule appointment with healthcare provider within 24-48 hours. Monitor symptoms for worsening."
        },
        {
            "id": 2,
            "name": "COVID-19",
            "description": "An infectious disease caused by the SARS-CoV-2 virus.",
            "risk_level": "High",
            "symptoms": [
                {"name": "Loss of taste/smell", "weight": 10},
                {"name": "Fever", "weight": 8},
                {"name": "Shortness of breath", "weight": 9},
                {"name": "Fatigue", "weight": 6},
                {"name": "Dry cough", "weight": 7},
                {"name": "Sore throat", "weight": 4}
            ],
            "recommendation": "Seek immediate care if experiencing difficulty breathing. Isolate and follow local health guidelines."
        },
        {
            "id": 3,
            "name": "Common Cold",
            "description": "A viral infection of your nose and throat.",
            "risk_level": "Low",
            "symptoms": [
                {"name": "Runny nose", "weight": 8},
                {"name": "Sneezing", "weight": 8},
                {"name": "Sore throat", "weight": 6},
                {"name": "Mild cough", "weight": 4},
                {"name": "Congestion", "weight": 5}
            ],
            "recommendation": "Monitor at home. Stay hydrated and rest. Consult a pharmacist for over-the-counter relief."
        },
        {
            "id": 4,
            "name": "Migraine",
            "description": "A neurological condition often characterized by intense, debilitating headaches.",
            "risk_level": "Medium",
            "symptoms": [
                {"name": "Headache", "weight": 9},
                {"name": "Nausea", "weight": 7},
                {"name": "Sensitivity to light", "weight": 8},
                {"name": "Fatigue", "weight": 4},
                {"name": "Blurred vision", "weight": 6}
            ],
            "recommendation": "Rest in a dark, quiet room. Schedule an appointment if episodes are frequent or severe."
        },
        {
            "id": 5,
            "name": "Seasonal Allergies",
            "description": "An immune system reaction to pollen, mold, or other outdoor allergens.",
            "risk_level": "Low",
            "symptoms": [
                {"name": "Itchy eyes", "weight": 9},
                {"name": "Sneezing", "weight": 7},
                {"name": "Runny nose", "weight": 7},
                {"name": "Watery eyes", "weight": 8}
            ],
            "recommendation": "Avoid known allergens. Over-the-counter antihistamines may provide relief."
        },
        {
            "id": 6,
            "name": "Strep Throat",
            "description": "A bacterial infection that may cause a sore, scratchy throat.",
            "risk_level": "Medium",
            "symptoms": [
                {"name": "Sore throat", "weight": 9},
                {"name": "Pain when swallowing", "weight": 8},
                {"name": "Fever", "weight": 6},
                {"name": "Swollen lymph nodes", "weight": 7}
            ],
            "recommendation": "Requires professional medical evaluation and potential antibiotic treatment."
        },
        {
            "id": 7,
            "name": "Asthma Attack",
            "description": "A condition in which your airways narrow and swell and may produce extra mucus.",
            "risk_level": "High",
            "symptoms": [
                {"name": "Shortness of breath", "weight": 10},
                {"name": "Wheezing", "weight": 9},
                {"name": "Chest tightness", "weight": 8},
                {"name": "Cough", "weight": 5}
            ],
            "recommendation": "Use rescue inhaler as prescribed. If symptoms do not improve, seek immediate emergency care."
        },
        {
            "id": 8,
            "name": "Food Poisoning",
            "description": "Illness caused by eating contaminated, spoiled, or toxic food.",
            "risk_level": "Medium",
            "symptoms": [
                {"name": "Nausea", "weight": 8},
                {"name": "Vomiting", "weight": 9},
                {"name": "Diarrhea", "weight": 8},
                {"name": "Stomach cramps", "weight": 7},
                {"name": "Fever", "weight": 4}
            ],
            "recommendation": "Stay hydrated. Consult a doctor if you experience high fever or persistent vomiting."
        },
        {
            "id": 9,
            "name": "Pneumonia",
            "description": "Infection that inflames air sacs in one or both lungs, which may fill with fluid.",
            "risk_level": "High",
            "symptoms": [
                {"name": "Cough with phlegm", "weight": 8},
                {"name": "Fever", "weight": 7},
                {"name": "Chills", "weight": 7},
                {"name": "Difficulty breathing", "weight": 9},
                {"name": "Chest pain", "weight": 8}
            ],
            "recommendation": "Seek professional medical attention immediately for evaluation and treatment."
        },
        {
            "id": 10,
            "name": "Gastroenteritis (Stomach Flu)",
            "description": "An intestinal infection marked by watery diarrhea, abdominal cramps, and nausea.",
            "risk_level": "Medium",
            "symptoms": [
                {"name": "Diarrhea", "weight": 9},
                {"name": "Stomach cramps", "weight": 7},
                {"name": "Nausea", "weight": 7},
                {"name": "Low-grade fever", "weight": 4}
            ],
            "recommendation": "Increase fluid intake. Monitor for signs of dehydration. Consult a doctor if symptoms persist."
        },
        {
            "id": 11,
            "name": "Dehydration",
            "description": "A condition caused by the excessive loss of water from the body.",
            "risk_level": "Medium",
            "symptoms": [
                {"name": "Extreme thirst", "weight": 8},
                {"name": "Fatigue", "weight": 6},
                {"name": "Dizziness", "weight": 8},
                {"name": "Dark-colored urine", "weight": 9},
                {"name": "Confusion", "weight": 7}
            ],
            "recommendation": "Drink water or electrolyte solutions immediately. If dizziness or confusion persists, seek care."
        },
        {
            "id": 12,
            "name": "Tension Headache",
            "description": "A mild to moderate pain that is often described as feeling like a tight band around the head.",
            "risk_level": "Low",
            "symptoms": [
                {"name": "Headache", "weight": 8},
                {"name": "Neck stiffness", "weight": 6},
                {"name": "Scalp tenderness", "weight": 5}
            ],
            "recommendation": "Over-the-counter pain relievers and stress management may help. Monitor for recurring patterns."
        }
    ]
}


# ============================================
# HELPER FUNCTIONS
# ============================================

def get_all_symptoms():
    """
    Extract all unique symptom names from the medical data.
    Returns a sorted list of symptoms.
    
    How it works:
    1. Create an empty set (sets don't allow duplicates)
    2. Loop through each condition
    3. Loop through each symptom in that condition
    4. Add symptom name to the set
    5. Convert set to sorted list and return
    """
    symptoms_set = set()  # Empty set to store unique symptoms
    
    # Loop through all conditions
    for condition in MEDICAL_DATA["conditions"]:
        # Loop through all symptoms in this condition
        for symptom in condition["symptoms"]:
            symptoms_set.add(symptom["name"])
    
    # Convert to sorted list and return
    return sorted(list(symptoms_set))


def analyze_symptoms(selected_symptoms):
    """
    Analyze selected symptoms and return top 3 matching conditions.
    
    How it works:
    1. For each condition, find matching symptoms
    2. Calculate confidence score based on weights
    3. Sort by confidence (highest first)
    4. Return top 3 results
    
    Returns: List of dictionaries with condition info and confidence scores
    """
    results = []
    
    for condition in MEDICAL_DATA["conditions"]:
        # Find which symptoms match this condition
        matched_symptoms = []
        matched_weight = 0
        
        for symptom in condition["symptoms"]:
            if symptom["name"] in selected_symptoms:
                matched_symptoms.append(symptom["name"])
                matched_weight += symptom["weight"]
        
        # Skip if no symptoms matched
        if len(matched_symptoms) == 0:
            continue
        
        # Calculate total possible weight for this condition
        total_weight = sum(s["weight"] for s in condition["symptoms"])
        
        # Calculate confidence percentage
        confidence = round((matched_weight / total_weight) * 100)
        
        # Add to results
        results.append({
            "condition": condition,
            "matched_symptoms": matched_symptoms,
            "confidence": confidence
        })
    
    # Sort by confidence (highest first)
    results.sort(key=lambda x: x["confidence"], reverse=True)
    
    # Return top 3
    return results[:3]


def get_overall_risk(results):
    """
    Determine the overall risk level from the results.
    Returns the highest risk level found.
    
    Logic: High > Medium > Low
    """
    if len(results) == 0:
        return "Low"
    
    risk_priority = {"High": 3, "Medium": 2, "Low": 1}
    highest_risk = "Low"
    
    for result in results:
        condition_risk = result["condition"]["risk_level"]
        if risk_priority[condition_risk] > risk_priority[highest_risk]:
            highest_risk = condition_risk
    
    return highest_risk


def get_risk_color(risk_level):
    """
    Return a color for each risk level.
    Used for styling in the app.
    """
    colors = {
        "High": "red",
        "Medium": "orange",
        "Low": "green"
    }
    return colors.get(risk_level, "gray")
