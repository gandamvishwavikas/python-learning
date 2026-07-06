class mobile :
    def __init__(self,model,camera):
        self.model= model
        self.camera = camera
    
    def call(self,number):
        print("calling...!") 

mobile_obj = mobile("realme-6_pro","64mp") 

print(mobile_obj)