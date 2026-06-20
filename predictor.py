import pickle


model = pickle.load(
    open("models/diagnosis_model.pkl","rb")
)


symptoms = pickle.load(
    open("models/symptoms.pkl","rb")
)



def predict_disease(selected):

    data=[]


    for symptom in symptoms:

        if symptom in selected:
            data.append(1)
        else:
            data.append(0)


    prediction = model.predict([data])[0]


    probability = max(
        model.predict_proba([data])[0]
    ) * 100


    return prediction, round(probability,2)