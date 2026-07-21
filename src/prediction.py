import pandas as pd


def predict_customer(model, customer):

    prediction = model.predict(customer)

    probability = model.predict_proba(customer)

    churn_probability = probability[0][1] * 100

    return prediction, churn_probability