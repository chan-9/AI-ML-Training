# Training Data for Supervised Learning
# 1. Data Collection
hours = [1,2,3,4,5] # Input -> hours
marks = [12,14,16,18,20] # Correct answers -> marks
# => Y = mX + b => Output => 1 => 2, 2 => 4, 3 => 6, ...
 
# 2. Model Definition => Y = mX + b
# m(slope), b(intercept)
m = 0.0 # starting with a guess of slope
# how much marks increase when increase by 1 hour
 
b = 0.0 # statring with a guess of intercept
# marks when hours = 0
 
 
learning_rate = 0.01
# how big each update step is
# Too big => jump wildly over the optimal value
# Too small => very slow convergence
 
epochs = 1000
# number of iterations
# how many times we repeat the learning process over the entire dataset
 
 
# 3. Training Loop
for epoch in range(epochs):
 
    total_dm = 0.0 # we will collect how much change m needs to have
 
    total_db = 0.0 # we will collect how much change b needs to have
 
    # a = [1,2,3,4]
    # b = [5,6,7,8] => lists => python => data structures
    # => {} => dictionaries => key-value pairs
    #  1->5, 2->6, 3->7, 4->8
 
    # Going through with each training exampl
    for x,y in zip(hours,marks):
        # zip function ties two or more lists together
        # match positiong get connected x[0] with y[0], x[1] with y[1], ...
        # 1. Make a prediction using m => slope and b => intercept
        y_pred = m * x + b # predicted output
        # y_pred = 0.0 * 1 + 0.0 => 0.0
        # y_pred = 0.01 * 1 + 0.01
        # y_pred = 2.0
        # 2. Calculate the error how far off we are
        error = y_pred - y
        # error = 0.0 - 2 => -2.0
 
        # 3. Add contribution to gradient
        total_dm += error * x # => total_dm = total_dm + (error * x)
        # error * x => -2.0 * 1 => -2.0
        # error * x => +0.1 * 1 => 0.1
        # error * x => +0.99 * 1 => 0.99
        # error * x => +1.99 * 1 => 1.99
        # if x is bigger more hours, errors more for slope
        # 4. Add contribution to gradient for b
        total_db += error
        # error => -2.0
        # error => +0.1
        # error => +0.99
        # error => +1.99   
        
 
        #5. Average the gradients
        n = len(hours)
        #=> how many training examples i have to take
        avg_dm = total_dm / n
        avg_db = total_db / n
        # the average contributon from all point
        # avg_dm = (-2.0 + 0.1 + 0.99 + 1.99 + 2.99) / 5
        
        # 6. updating the m and b
        # using the opposite diretion of error
        m = m - learning_rate * avg_dm
        b = b - learning_rate * avg_db
        print("Learned scope (m):", m)
        print("Learned intercept (b):", b)
 
        # 7. Predicting after training
new_hours = 6.5
predicted_marks = m * new_hours + b
print("If a student studies for", new_hours, "hours, predicted marks:", predicted_marks)