import streamlit as st
import pickle

# Load the pre-trained model and vectorizer from the pickle files
with open("rf.pkl", "rb") as f:
    clf = pickle.load(f)

with open("vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

# Define the Streamlit app
st.title("Yoruba News Classification Model")

text = st.text_input("Enter text to classify:")

if text:
    # Make a prediction with the model
    X_test = vectorizer.transform([text])
    y_pred = clf.predict(X_test)

    # Display the results
    st.write("Class label:", y_pred[0])
