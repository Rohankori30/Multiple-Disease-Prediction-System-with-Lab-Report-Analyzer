# import libraries
import pickle
import streamlit as st
from streamlit_option_menu import option_menu
import pytesseract


pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'


#Loading Models
diab_model = pickle.load(open("./SavedModels/Diabetes.sav",'rb'))
heart_model = pickle.load(open("./SavedModels/Heart.sav",'rb'))
lung_model = pickle.load(open("./SavedModels/lung_cancer.sav",'rb'))

# Sidebar for Navigation
with st.sidebar:
    selected = option_menu('Multiple Disease Prediction System',
                           ['Lab Report Analyzer',
                            'Diabetes Prediction',
                            'Heart-Disease Prediction',
                            'Lung-Cancer Prediction'],
                           icons = ['file-medical','activity', 'heart', 'lungs'],
                           default_index = 0)

# Lab-Report Analyzer Page
if (selected == 'Lab Report Analyzer'):
    st.title("🧪 Smart Lab Report Analyzer")

    uploaded_file = st.file_uploader("Upload Lab Report", type=["jpg", "png", "pdf"])

    if uploaded_file:
        from ocr_utils import extract_text
        from parser import extract_values, detect_abnormalities, health_score
        
        text = extract_text(uploaded_file)
        st.subheader("Extracted Text")
        st.write(text)

        data = extract_values(text)
        st.subheader("Extracted Values")
        st.write(data)

        abnormalities = detect_abnormalities(data)
        st.subheader("Abnormalities")
        st.write(abnormalities)
        
        score = health_score(abnormalities)
        st.metric("Health Score", score)
        st.progress(score/100)
        
         
# Diabetes Prediction Page
if(selected == 'Diabetes Prediction'):
    st.title("Diabetes Prediction Model")
    
    #getting input from user
    col1, col2, col3 = st.columns(3)
    
    with col1:
        Pregnancies = st.number_input('Number of Pregnancies',min_value=0, max_value=20)
    with col2:
        Glucose = st.number_input('Glucose Level', min_value=0, max_value=400)
    with col3:
        BloodPressure = st.number_input('Blood Pressure(mm Hg)', min_value=0, max_value=200)
    with col1:
        SkinThickness = st.number_input('Skin Thickness(mm)', min_value=0, max_value=150)
    with col2:
        Insulin = st.number_input('Insulin Level', min_value=0, max_value=1000)
    with col3:
        BMI = st.number_input('BMI Value', min_value=0.0, max_value=80.0, step=0.1)
    with col1:
        DiabetesPedigreeFunction = st.number_input('Diabetes Pedigree Fuction', min_value=0.00, max_value=5.00)
    with col2:
        Age = st.number_input('Age', min_value=0, max_value=150)
        
    # Code for Prediction
    diab_diagnosis = ''
    
    # Creating a Button for Prediction
    if st.button('Diabetes Test Result'):
        diab_prediction = diab_model.predict(
            [[Pregnancies,Glucose,BloodPressure,SkinThickness,Insulin,BMI,DiabetesPedigreeFunction,Age]]
        )
        if(diab_prediction[0] == 1):
            diab_diagnosis = "The Person is Diabetic"
        else:
            diab_diagnosis = "The Person is not Diabetic"
    st.success(diab_diagnosis)
    
# Heart-disease prediction page
if(selected == 'Heart-Disease Prediction'):
    st.title('Heart-Disease Prediction Model') 
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        age = st.number_input('Age', min_value=0, max_value=150)
    with col2:
        sex = st.selectbox('Gender', ["Female", "Male"])
    with col3:
        cp = st.selectbox('Chest Pain Type', ["Typical Angina", "Atypical Angina", "Non-anginal Pain", "Asymptomatic"])     # Values: 0 = Typical angina, 1 = Atypical angina, 2 = Non-anginal Pain, 3 = Asymptomatic
    with col4:
        trestbps = st.number_input('Resting Blood Pressure(mm Hg)', min_value=0, max_value=300)
    with col1:
        chol = st.number_input('Serum Cholestrol Level(mg/dl)', min_value=0)
    with col2:
        fbs = st.selectbox('Fasting Blood Sugar', ["<= 120 mg/dl","> 120 mg/dl"])      # values: 1 = True , 0 = False
    with col3:
        restecg = st.selectbox('Resting ECG',["Normal","ST-T wave abnormality","Left venticular hypertrophy"])    # Values: 0 = Normal, 1 = ST-T wave abnormality, 2 = Left venticular hypertrophy 
    with col4:
        thalach = st.number_input('Maximum Heart-Rate Achieved', min_value=60, max_value=202)
    with col1:
        exang = st.selectbox('Exercise-induced angina',["Yes", "No"])  # Values: 1 = Yes, 0 = No
    with col2:
        oldpeak = st.number_input('OldPeak', min_value=0.0, max_value=10.0)  # ST depression induced by exercise relative to rest
    with col3:
        slope = st.selectbox('Slope of the Peak Exercise',["Upsloping", "Flat", "Downsloping"])    # Values: 0 = Upsloping, 1 = Flat, 2 = Downsloping
    with col4:
        ca = st.number_input('No.of Major Vessels(0-3)',min_value=0, max_value=3)
    with col1:
        thal = st.selectbox('Thalassemia Type',["Normal","Fixed defect","Reversible defect"])    # Values: 1 = Normal, 2 = Fixed defect, 3 = Reversible defect
    
    sex = 0 if sex == "Female" else 1 
    cp = ["Typical Angina","Atypical Angina","Non-anginal Pain","Asymptomatic"].index(cp)
    fbs = 1 if fbs == "> 120 mg/dl" else 0
    restecg = ["Normal","ST-T wave abnormality","Left venticular hypertrophy"].index(restecg)
    exang = 1 if exang == "Yes" else 0
    slope = ["Upsloping", "Flat", "Downsloping"].index(slope)
    thal = ["Normal","Fixed defect","Reversible defect"].index(thal)
    
    heart_diagnosis = ''
    if st.button('Heart-Disease Test Result'):
        heart_prediction = heart_model.predict(
            [[age,sex,cp,trestbps,chol,fbs,restecg,thalach,exang,oldpeak,slope,ca,thal]]
        )
        if(heart_prediction[0] == 1):
            heart_diagnosis = "The Person has Heart Disease"
        else:
            heart_diagnosis = "The Person does not have Heart Disease"
    st.success(heart_diagnosis)
    
# Lung-Cancer disease page
if(selected == 'Lung-Cancer Prediction'):
    st.title('Lung-Cancer Prediction Model')
    
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        GENDER = st.selectbox('Gender',["Female","Male"])
    with col2:
        AGE = st.number_input('Age', min_value=0, max_value=150)
    with col3:
        SMOKING = st.selectbox('Smoking',["No","Yes"])
    with col4:
        YELLOW_FINGERS = st.selectbox('Yellow fingers',["No","Yes"])
    with col5:
        ANXIETY = st.selectbox('Anxiety',["No","Yes"])
    with col1:
        PEER_PRESSURE = st.selectbox('Peer Pressure',["No","Yes"])
    with col2:
        CHRONIC_DISEASE= st.selectbox('Chronic Disease',["No","Yes"])
    with col3:
        FATIGUE = st.selectbox('Fatigue',["No","Yes"])
    with col4:
        ALLERGY = st.selectbox('Allergy',["No","Yes"])
    with col5:
        WHEEZING = st.selectbox('Wheezing',["No","Yes"])
    with col1:
        ALCOHOL_CONSUMING= st.selectbox('Alcohol Consuming',["No","Yes"])
    with col2:
        COUGHING= st.selectbox('Coughing',["No","Yes"])
    with col3:
        SHORTNESS_OF_BREATH = st.selectbox('Shortness of Breath',["No","Yes"])
    with col4:
        SWALLOWING_DIFFICULTY = st.selectbox('Swallowing Difficulty',["No","Yes"])
    with col5:
        CHEST_PAIN = st.selectbox('Chest Pain',["No","Yes"])
    
    GENDER = 0 if GENDER == "Female" else 1
    SMOKING = 1 if SMOKING == "No" else 2
    YELLOW_FINGERS = 1 if YELLOW_FINGERS == "No" else 2
    ANXIETY = 1 if ANXIETY == "No" else 2
    PEER_PRESSURE = 1 if PEER_PRESSURE == "No" else 2
    CHRONIC_DISEASE = 1 if CHRONIC_DISEASE == "No" else 2
    FATIGUE = 1 if FATIGUE == "No" else 2
    ALLERGY = 1 if ALLERGY == "No" else 2
    WHEEZING = 1 if WHEEZING == "No" else 2
    ALCOHOL_CONSUMING = 1 if ALCOHOL_CONSUMING == "No" else 2
    COUGHING = 1 if COUGHING == "No" else 2
    SHORTNESS_OF_BREATH = 1 if SHORTNESS_OF_BREATH == "No" else 2
    SWALLOWING_DIFFICULTY = 1 if SWALLOWING_DIFFICULTY == "No" else 2
    CHEST_PAIN = 1 if CHEST_PAIN == "No" else 2
       
    lung_diagnosis = ''
    if st.button("Lung-Cancer Test Result"):
        lung_prediction = lung_model.predict(
            [[GENDER,AGE,SMOKING,YELLOW_FINGERS,ANXIETY,PEER_PRESSURE,CHRONIC_DISEASE,FATIGUE,ALLERGY,WHEEZING,ALCOHOL_CONSUMING,COUGHING,SHORTNESS_OF_BREATH,SWALLOWING_DIFFICULTY,CHEST_PAIN]]
        )
        if(lung_prediction[0] == 1):
            lung_diagnosis = "The Person has Lung-Cancer"
        else:
            lung_diagnosis = "The Person does not have Lung-Cancer"
            
    st.success(lung_diagnosis)
    
    
