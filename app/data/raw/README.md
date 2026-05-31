# BUILDING A NN FROM SCRATCH

This project was followed along from a guide in this youtube video: https://www.youtube.com/watch?v=w8yWXqWQYmU&t=1463s

## OneNote of logic and math found here

awdawd




# Logic of the NN

## Forward Propagation

A[0] = X (Input)
Z[1] = W[1] (Weight) A[0] + b[1] (Bias)

A[1] = ReLU(z[1])
where
ReLU(x) = {x if x > 0; 0 if x <= 0

Z[2] = W[2]A[1] + b[2]

A[2] = softmax(Z[2])
where
softmax = (e^(z)i) / (sum(e^(z)i))

## Backwards Propagation

dZ[2] (error of second layer) = A[2] - Y (one-hot encoded where: y = 3 --> [0, 0, 0, 1, ...] (1 column)
dW[2] (error of weight) = 1/m dZ[2]A[1][Transpose]
db[2] (error of bias) = 1/m sum(dZ[2])
dZ[1] = W[2][Transpose]dZ[2] * derivative of activation function
dW[1] = 1/m dZ[1]X[Transpose]
db[1] = 1/m sum(dZ[1])

## Update Parameters

W[1] = W[1] - [alpha]dW[1]
b[1] = b[1] [alpha]db[1]
W[2] = W[2] - [alpha]dW[2]
b[2] = b[2] [alpha]db[2]

Where alpha is the learning rate



# Process

Set number of iterations to go through:

forward propagation --> backward propagation --> update params --> forward propagation ...
                                                                            
