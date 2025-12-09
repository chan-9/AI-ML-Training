# AI chat function
# def ai_chatbot(message):
#     msg = message.lower()

#     if "hello" in msg:
#         return "Hello"
#     elif "order" in msg:
#         return "Hi"
#     elif "bye" in msg:
#         return "G Bye"
#     else:
#         return "response fail"

# user_msg = input("you: ")
# reply = ai_chatbot(user_msg)
# print("bot:", reply)


# ML
#1
# from sklearn.linear_model import LinearRegression
# import numpy as np

# x = np.array([[1], [2], [3], [4]])  # Hours
# y = np.array([40, 50, 60, 70])      # Marks

# model = LinearRegression()
# model.fit(x, y)

# print(model.predict([[5]]))

#2
# from sklearn.linear_model import LinearRegression
# import numpy as np

# # Training data
# x = np.array([[1], [2], [3], [4]])   # Hours
# y = np.array([40, 50, 60, 80])       # Marks

# model = LinearRegression()
# model.fit(x, y)

# # Test values
# X_test = np.array([[1], [2], [3], [4], [5]])
# predictions = model.predict(X_test)

# for x_val, pred in zip(X_test, predictions):
#     print(f"Input: {x_val[0]}  →  Predicted Output: {pred:.2f}")

# print(model.predict([[6], [7], [8]]))

#3
a=[1,2,3,4]
b=[5,6,7,8]
sum = 0;
for i in a:
    # for j in b:
        sum +=i
print(sum)





