import keras.models as tf
import numpy as np

actions = np.array(['front', 'back', 'idle'])

model = tf.load_model("models/action_model1_best.keras")
 

x_test = np.load("tests/x_test.npy")
y_test = np.load("tests/y_test.npy")

test_loss, test_accuracy = model.evaluate(x_test, y_test)

print(f"Test accuracy: {test_accuracy:.4f}")
print(f"Test loss: {test_loss:.4f}")

