from sklearn.linear_model import LinearRegression
import random

def train_model():
    X = []
    y = []

    for _ in range(100):
        distance = random.randint(1, 10)
        traffic = random.randint(1, 10)
        time = distance * (1 + traffic * 0.1)

        X.append([distance, traffic])
        y.append(time)

    model = LinearRegression()
    model.fit(X, y)

    return model