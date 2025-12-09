# Training Data for Supervised Learning
# 1. Data Collection
x = [1,2,3,4,5] # Inputs -> hours
y = [24,6,8,10] # Correct answeers -> marks
# => Y = 2X + 10 => Output => 1 => 2, 2 => 4, 3 => 6, ...

# 2. Model Definition => Y = mX + b
# m(slope), b(intercept)
m = 0.0 # starting with a guess of slope
b = 0.0 # starting with a gues of intercept by 1 hour

learning_rate = 0.01  # how  big each update step is
epochs = 1000 # number of iterations

# 3. Training Loop