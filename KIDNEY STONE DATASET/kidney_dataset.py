import matplotlib.pyplot as plt
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D,MaxPooling2D,Flatten,Dense,Dropout
from tensorflow.keras.preprocessing.image import ImageDataGenerator

tf.random.set_seed(42)

#Data preprocessing
print("\n\nData started preprocessing\n\n")
datagen = ImageDataGenerator(rescale = 1 / 255.)

train_set = "F:/SEMESTER 5/STAFF GUIDED PROJECT/KIDNEY STONE DATASET/KINDNEY STONE DETECTION/train/classification"
validation_set = "F:/SEMESTER 5/STAFF GUIDED PROJECT/KIDNEY STONE DATASET/KINDNEY STONE DETECTION/valid/classification"
test_set = "F:/SEMESTER 5/STAFF GUIDED PROJECT/KIDNEY STONE DATASET/KINDNEY STONE DETECTION/test/classification"

train_gen = datagen.flow_from_directory(train_set,batch_size = 32 ,target_size = (224,224),class_mode = "binary")
valid_gen = datagen.flow_from_directory(validation_set,batch_size = 32 ,target_size = (224,224),class_mode = "binary")
test_gen = datagen.flow_from_directory(test_set,batch_size = 32,target_size = (224,224),class_mode = "binary",shuffle = False)

#Build model
print("\n\nCNN Model Building Started\n\n")
model = Sequential([
    Conv2D(32,(3,3),activation = "relu",input_shape = (224,224,3)),
    MaxPooling2D(2,2),

    Conv2D(64, (3,3), activation="relu"),
    MaxPooling2D(2,2),

    Conv2D(128, (3,3), activation="relu"),
    MaxPooling2D(2,2),

    Flatten(),
    Dense(128,activation = "relu"),
    Dropout(0.5),
    Dense(1,activation = "sigmoid")

])

#Compile model
print("\n\nModel Compilation Started\n\n")
model.compile(optimizer = "adam",loss = "binary_crossentropy",metrics = ["accuracy"])
model.summary()

#Train model
print("\n\nModel Training Started\n\n")
history = model.fit(train_gen,validation_data = valid_gen,epochs = 10)


#Evaluating Test Data
print("\n\nEvaluating of Test Set Started\n\n")
test_loss,test_accuracy = model.evaluate(test_gen)
print(f"Test Accuracy: {test_accuracy*100:.2f}%")
print(f"Test Loss: {test_loss:.4f}")


#Predicted data of test set
print("\n\nPrediction of Test Set\n\n")
predictions = model.predict(test_gen)
predicted_classes = (predictions > 0.5).astype("int32")

true_classes = test_gen.classes
class_labels = list(test_gen.class_indices.keys())

for i in range(10):
    print(f"Image {i+1}: Predicted={class_labels[predicted_classes[i][0]]}, True={class_labels[true_classes[i]]}")



#Performance evaluation of Train,Validation,Test set
print("\n\nPerformance Evaluation of Train and Validation set Started")
plt.title("Performance Evaluation of Train And Validation set")
plt.plot(history.history['accuracy'],label = "Train Accuracy")
plt.plot(history.history['val_accuracy'],label = "Validation Accuracy")

plt.axhline(y=test_loss, color='r', linestyle='--', label=f"Test Loss ({test_loss:.4f})")
plt.xlabel("Epochs")
plt.ylabel("Loss")

plt.legend()
plt.show()

