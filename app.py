import streamlit as st
import pickle


def main():
    st.title(":red[Insurance Premium Prediction]")

    age=st.text_input("Enter your age: ")

    sex=st.selectbox("Sex: ",options=["Female","Male"])
    sex_option=["Female","Male"]
    sex=sex_option.index(sex)

    bmi=st.text_input("BMI: ")

    child=st.text_input("Number of Children: ")

    smoking=st.selectbox("Do you smoke: ",options=["No","Yes"])
    smoke=["No","Yes"]
    smoking=smoke.index(smoking)

    region=st.selectbox("Enter your Region: ",options=['northeast','northwest','southeast','southwest'])
    region_selection=['northeast','northwest','southeast','southwest']
    region=region_selection.index(region)

    features=[age,sex,bmi,child,smoking,region]
    model=pickle.load(open('insurance_model.sav','rb'))
    scaler=pickle.load(open('insurance_scaler.sav','rb'))

    pred=st.button("Predict")

    if pred:
        result=model.predict(scaler.transform([features]))
        result=result.item()
        st.write(f"Your Premium is  {result:.2f} Rs")





main()