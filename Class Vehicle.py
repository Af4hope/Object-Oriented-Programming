# create class
class Vehicle:

     # create init method
    def __init__(self,brand, model):
        self.brand = brand
        self.model = model
    #Object creation
modelx = Vehicle("BMW", "Model X")
# access the variables inside init method
print("Brand: {}".format(modelx.brand))
print("Model: {}".format(modelx.model))