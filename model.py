from sklearn.ensemble import RandomForestClassifier

def train_model():
    X = [
        [30,50,1],[35,40,0],[28,70,2],
        [32,60,1],[40,30,0],[25,80,2]
    ]
    y = ["Wheat","Bajra","Rice","Wheat","Bajra","Rice"]

    model = RandomForestClassifier(n_estimators=20)
    model.fit(X,y)
    return model

model = train_model()

def predict_crop(temp, humidity, soil):
    soil_map = {"sandy":0,"loamy":1,"clay":2}
    return model.predict([[temp, humidity, soil_map[soil]]])[0]