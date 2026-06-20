def get_recommendation(disease):


    data={


    "GERD":{
        "doctor":"Gastroenterologist",
        "precautions":[
            "Avoid spicy food",
            "Eat smaller meals",
            "Avoid lying down after eating"
        ]
    },


    "Dengue":{
        "doctor":"General Physician",
        "precautions":[
            "Drink plenty of fluids",
            "Take proper rest",
            "Monitor fever"
        ]
    },


    "Diabetes":{
        "doctor":"Endocrinologist",
        "precautions":[
            "Maintain healthy diet",
            "Exercise regularly",
            "Monitor sugar levels"
        ]
    },


    "Migraine":{
        "doctor":"Neurologist",
        "precautions":[
            "Avoid stress",
            "Sleep properly",
            "Stay hydrated"
        ]
    },


    "Common Cold":{
        "doctor":"General Physician",
        "precautions":[
            "Drink warm fluids",
            "Rest properly"
        ]
    }


    }


    return data.get(
        disease,
        {
        "doctor":"General Physician",
        "precautions":[
            "Consult doctor",
            "Stay hydrated"
        ]
        }
    )