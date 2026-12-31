import tensorflow as tf
from sklearn.metrics import confusion_matrix, accuracy_score
import numpy as np

actions = np.array(['hello', 'thanks', 'iloveyou'])

model = tf.keras.models.load_model("models/action_model10_best.keras")

data = np.load("datasets/action_model10_data.npz")

x_test = data["x_test"]
y_test = data["y_test"]

predictions = model.predict(x_test, verbose=0)

ytrue = np.argmax(y_test, axis=1)
ypred = np.argmax(predictions, axis=1)

print(ytrue)
print(confusion_matrix(ytrue, ypred))
print(accuracy_score(ytrue, ypred))

