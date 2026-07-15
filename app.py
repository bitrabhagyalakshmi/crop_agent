import streamlit as st
import pandas as pd
import joblib

# -----------------------------
# Load Model
# -----------------------------
model = joblib.load("crop_recommendation_model.pkl")
label_encoder = joblib.load("label_encoder.pkl")

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="🌾 AI Crop Recommendation Agent",
    page_icon="🌱",
    layout="centered"
)

st.title("🌾 AI Crop Recommendation Agent")
st.markdown("### Enter Soil and Weather Details")

# -----------------------------
# Crop Information Database
# -----------------------------
crop_info = {

"rice":{
"season":"Kharif",
"harvest":"120-150 days",
"water":"High",
"soil":"Clay Soil",
"ph":"5.5 - 7.0",
"yield":"4-6 tons/hectare",
"fertilizer":["Urea","DAP","MOP"],
"irrigation":"Maintain standing water",
"precautions":[
"Use certified seeds",
"Control weeds regularly",
"Maintain water level",
"Monitor stem borer attacks"
]
},

"maize":{
"season":"Kharif / Rabi",
"harvest":"90-120 days",
"water":"Medium",
"soil":"Loamy Soil",
"ph":"5.8 - 7.0",
"yield":"5-7 tons/hectare",
"fertilizer":["Urea","DAP","Potash"],
"irrigation":"Every 7-10 days",
"precautions":[
"Avoid waterlogging",
"Control Fall Armyworm",
"Use healthy seeds",
"Maintain spacing"
]
},

"chickpea":{
"season":"Rabi",
"harvest":"90-120 days",
"water":"Low",
"soil":"Loamy Soil",
"ph":"6.0 - 7.5",
"yield":"1.5-2 tons/hectare",
"fertilizer":["DAP","SSP"],
"irrigation":"Every 15 days",
"precautions":[
"Avoid excess irrigation",
"Use disease resistant seeds",
"Control wilt disease",
"Remove infected plants"
]
},

"kidneybeans":{
"season":"Kharif",
"harvest":"90-110 days",
"water":"Medium",
"soil":"Loamy Soil",
"ph":"5.5 - 6.5",
"yield":"2-3 tons/hectare",
"fertilizer":["Urea","DAP","Potash"],
"irrigation":"Once every 6-8 days",
"precautions":[
"Avoid waterlogging",
"Use certified seeds",
"Maintain proper drainage",
"Apply fungicide if required"
]
},

"pigeonpeas":{
"season":"Kharif",
"harvest":"150-180 days",
"water":"Low",
"soil":"Black Soil",
"ph":"6.0 - 7.5",
"yield":"1.5-2 tons/hectare",
"fertilizer":["DAP","Urea"],
"irrigation":"Every 12 days",
"precautions":[
"Remove weeds",
"Use healthy seeds",
"Control pod borer",
"Maintain drainage"
]
},

"mothbeans":{
"season":"Kharif",
"harvest":"70-90 days",
"water":"Low",
"soil":"Sandy Soil",
"ph":"6.0 - 7.5",
"yield":"1-1.5 tons/hectare",
"fertilizer":["DAP"],
"irrigation":"Every 10 days",
"precautions":[
"Avoid over irrigation",
"Use quality seeds",
"Control insects",
"Maintain field hygiene"
]
},

"mungbean":{
"season":"Kharif",
"harvest":"60-70 days",
"water":"Low",
"soil":"Loamy Soil",
"ph":"6.2 - 7.2",
"yield":"1.2 tons/hectare",
"fertilizer":["DAP","Urea"],
"irrigation":"Every 8 days",
"precautions":[
"Use treated seeds",
"Monitor pests",
"Avoid waterlogging",
"Timely harvesting"
]
},

"blackgram":{
"season":"Kharif",
"harvest":"80-90 days",
"water":"Medium",
"soil":"Clay Loam",
"ph":"6.5 - 7.8",
"yield":"1-1.5 tons/hectare",
"fertilizer":["DAP"],
"irrigation":"Every 10 days",
"precautions":[
"Use certified seed",
"Control aphids",
"Remove weeds",
"Proper drainage"
]
},

"lentil":{
"season":"Rabi",
"harvest":"100-120 days",
"water":"Low",
"soil":"Loamy Soil",
"ph":"6.0 - 7.5",
"yield":"1.5 tons/hectare",
"fertilizer":["DAP"],
"irrigation":"Every 15 days",
"precautions":[
"Use healthy seeds",
"Avoid excess irrigation",
"Control rust disease",
"Field sanitation"
]
},

"pomegranate":{
"season":"Year Round",
"harvest":"180-210 days",
"water":"Medium",
"soil":"Well-drained Loam",
"ph":"5.5 - 7.0",
"yield":"10-15 tons/hectare",
"fertilizer":["NPK","Compost"],
"irrigation":"Weekly",
"precautions":[
"Prune regularly",
"Control fruit borer",
"Avoid water stagnation",
"Apply organic manure"
]
},

"banana":{
"season":"Year Round",
"harvest":"11-12 months",
"water":"High",
"soil":"Loamy Soil",
"ph":"6.0 - 7.5",
"yield":"30-40 tons/hectare",
"fertilizer":["Urea","Potash","DAP"],
"irrigation":"Every 3-4 days",
"precautions":[
"Provide wind protection",
"Remove dead leaves",
"Control Panama disease",
"Use drip irrigation"
]
},
"mango":{
"season":"Summer",
"harvest":"4-5 months",
"water":"Medium",
"soil":"Well-drained Loamy Soil",
"ph":"5.5 - 7.5",
"yield":"8-10 tons/hectare",
"fertilizer":["NPK","Organic Compost"],
"irrigation":"Every 7-10 days",
"precautions":[
"Prune regularly",
"Control fruit flies",
"Avoid waterlogging",
"Use organic manure"
]
},

"grapes":{
"season":"Winter",
"harvest":"120-140 days",
"water":"Medium",
"soil":"Sandy Loam",
"ph":"6.5 - 7.5",
"yield":"20-25 tons/hectare",
"fertilizer":["Urea","DAP","Potash"],
"irrigation":"Weekly",
"precautions":[
"Prune vines",
"Control powdery mildew",
"Use drip irrigation",
"Remove infected leaves"
]
},

"watermelon":{
"season":"Summer",
"harvest":"80-100 days",
"water":"Medium",
"soil":"Sandy Loam",
"ph":"6.0 - 7.0",
"yield":"25-35 tons/hectare",
"fertilizer":["NPK","DAP"],
"irrigation":"Every 5 days",
"precautions":[
"Avoid excess watering",
"Control fruit rot",
"Maintain field hygiene",
"Use healthy seeds"
]
},

"muskmelon":{
"season":"Summer",
"harvest":"90-100 days",
"water":"Medium",
"soil":"Sandy Loam",
"ph":"6.0 - 6.8",
"yield":"15-20 tons/hectare",
"fertilizer":["DAP","Potash"],
"irrigation":"Every 5 days",
"precautions":[
"Control fruit flies",
"Avoid waterlogging",
"Use mulch",
"Maintain drainage"
]
},

"apple":{
"season":"Winter",
"harvest":"150-180 days",
"water":"Medium",
"soil":"Loamy Soil",
"ph":"5.5 - 6.8",
"yield":"10-15 tons/hectare",
"fertilizer":["NPK","Organic Compost"],
"irrigation":"Weekly",
"precautions":[
"Prune branches",
"Control apple scab",
"Use disease-free plants",
"Apply fungicide"
]
},

"orange":{
"season":"Winter",
"harvest":"240-300 days",
"water":"Medium",
"soil":"Loamy Soil",
"ph":"5.5 - 7.0",
"yield":"12-18 tons/hectare",
"fertilizer":["NPK","Urea"],
"irrigation":"Every 7 days",
"precautions":[
"Control citrus canker",
"Maintain orchard hygiene",
"Prune dead branches",
"Apply micronutrients"
]
},

"papaya":{
"season":"Year Round",
"harvest":"8-10 months",
"water":"Medium",
"soil":"Well-drained Loamy Soil",
"ph":"6.0 - 7.0",
"yield":"35-50 tons/hectare",
"fertilizer":["Urea","DAP","Potash"],
"irrigation":"Every 5 days",
"precautions":[
"Avoid water stagnation",
"Control papaya mosaic virus",
"Use healthy seedlings",
"Remove infected plants"
]
},

"coconut":{
"season":"Year Round",
"harvest":"12 months",
"water":"High",
"soil":"Sandy Loam",
"ph":"5.2 - 8.0",
"yield":"80-100 nuts/tree/year",
"fertilizer":["NPK","Organic Manure"],
"irrigation":"Every 7 days",
"precautions":[
"Control rhinoceros beetle",
"Provide sufficient irrigation",
"Apply organic manure",
"Remove dried leaves"
]
},

"cotton":{
"season":"Kharif",
"harvest":"160-180 days",
"water":"Medium",
"soil":"Black Soil",
"ph":"6.0 - 8.0",
"yield":"2-3 tons/hectare",
"fertilizer":["Urea","DAP","Potash"],
"irrigation":"Every 10 days",
"precautions":[
"Control bollworm",
"Use Bt cotton seeds",
"Maintain field sanitation",
"Avoid waterlogging"
]
},

"jute":{
"season":"Kharif",
"harvest":"120-150 days",
"water":"High",
"soil":"Alluvial Soil",
"ph":"6.0 - 7.5",
"yield":"2-3 tons/hectare",
"fertilizer":["Urea","DAP"],
"irrigation":"Regular rainfall sufficient",
"precautions":[
"Maintain soil moisture",
"Remove weeds",
"Use certified seeds",
"Harvest at proper stage"
]
},

"coffee":{
"season":"Monsoon",
"harvest":"7-9 months",
"water":"Medium",
"soil":"Well-drained Loamy Soil",
"ph":"5.0 - 6.5",
"yield":"800-1000 kg/hectare",
"fertilizer":["NPK","Organic Compost"],
"irrigation":"Every 10 days",
"precautions":[
"Provide shade",
"Control coffee berry borer",
"Apply organic manure",
"Prune regularly"
]
}
}
# -----------------------------
# Input Fields
# -----------------------------
st.subheader("🌱 Enter Soil and Weather Details")

N = st.number_input("Nitrogen (N)", min_value=0.0, max_value=140.0, value=90.0)
P = st.number_input("Phosphorus (P)", min_value=0.0, max_value=145.0, value=42.0)
K = st.number_input("Potassium (K)", min_value=0.0, max_value=205.0, value=43.0)

temperature = st.number_input(
    "Temperature (°C)",
    min_value=0.0,
    max_value=50.0,
    value=25.0
)

humidity = st.number_input(
    "Humidity (%)",
    min_value=0.0,
    max_value=100.0,
    value=60.0
)

ph = st.number_input(
    "Soil pH",
    min_value=3.5,
    max_value=10.0,
    value=6.5
)

rainfall = st.number_input(
    "Rainfall (mm)",
    min_value=0.0,
    max_value=500.0,
    value=100.0
)

# -----------------------------
# Prediction
# -----------------------------
if st.button("🌾 Recommend Crop"):

    if (
        N < 0 or P < 0 or K < 0 or
        temperature < 0 or
        humidity < 0 or humidity > 100 or
        ph < 3.5 or ph > 10 or
        rainfall < 0
    ):
        st.error("❌ Please enter valid agricultural values.")
        st.stop()

    input_df = pd.DataFrame(
        [[N,P,K,temperature,humidity,ph,rainfall]],
        columns=[
            "N",
            "P",
            "K",
            "temperature",
            "humidity",
            "ph",
            "rainfall"
        ]
    )

    prediction = model.predict(input_df)
    crop = label_encoder.inverse_transform(prediction)[0].lower()

    confidence = 100

    if hasattr(model,"predict_proba"):
        confidence = model.predict_proba(input_df).max()*100

    st.success(f"🌾 Recommended Crop : **{crop.title()}**")

    st.metric("Confidence Score",f"{confidence:.2f}%")

    if confidence>=90:
        st.success("✅ High Confidence Prediction")

    elif confidence>=70:
        st.warning("⚠ Moderate Confidence Prediction")

    else:
        st.error("❌ Low Confidence Prediction")

    if crop in crop_info:

        info = crop_info[crop]

        st.markdown("---")
        st.subheader("📋 Crop Details")

        col1,col2 = st.columns(2)

        with col1:
            st.info(f"🌱 Growing Season\n\n{info['season']}")
            st.info(f"🌾 Harvest Time\n\n{info['harvest']}")
            st.info(f"💧 Water Requirement\n\n{info['water']}")
            st.info(f"🌍 Suitable Soil\n\n{info['soil']}")

        with col2:
            st.info(f"🧪 Ideal pH\n\n{info['ph']}")
            st.info(f"📈 Expected Yield\n\n{info['yield']}")
            st.info(f"🚿 Irrigation\n\n{info['irrigation']}")

        st.markdown("## 🌿 Recommended Fertilizers")

        for fert in info["fertilizer"]:
            st.success(f"✅ {fert}")

        st.markdown("## ⚠ Precautions")

        for item in info["precautions"]:
            st.warning(f"✔ {item}")

        st.markdown("---")

        st.info("""
### 📢 Farmer Advisory

• Perform a soil test before cultivation.

• Use certified quality seeds.

• Follow proper irrigation practices.

• Apply fertilizers according to soil nutrient levels.

• Monitor pests and diseases regularly.

• Consult your local agricultural officer before making large-scale farming decisions.

**This recommendation is generated using an AI Machine Learning model.**
""")