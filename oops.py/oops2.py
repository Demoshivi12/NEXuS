# 

# my_car = car()
# print(my_car.display_info())
# import pwd 
# pwd.getpwuid(1000)
# pwd.getpwuid(1000)
# pwd.getpwuid(1000)
# pwd.getpwuid(1000)
# pwd.getpwuid(1000)
# pwd.getpwuid(1000)
# pwd.getpwuid(1000)
# pwd.getpwuid(1000)



# class car_Ev (car):
#     def __init__(self,brand,model, battry ,type):
        
#         super().__init__(brand,model)
#         self.brand=brand
#         self.model= model
#         self.battry = battry
#         self.type= type
#         def fullname(self):
#          return f"{self.brand}  {self.modle}{self.battry}"
#     def display_info(self):
#         return f"Brand: {self.brand}, Model: {self.model}, Battery: {self.battry}, Type: {self.type}"
    
# a=car_Ev("tesla","s3",75,"petrol")
# print(a.display_info())
# class car:
#     def __init__(self,brand,model):
#         self.brand= brand
#         self.model=model

# class car_petorl (car):
#     def __init__(self,brand,model,petrol,desile):
#         super().__init__(brand,model)
#         self.petrol = petrol
#         self.desile= desile

#     def display_info(self):
#         return f"Brand: {self.brand}, Model: {self.model}, petrol: {self.petrol}, desile: {self.desile}"
    
# a=car_petorl("tesla","s3","petrol","desile")
# print(a.display_info())


class person:
    def __init__ (self,name, age,gender,address):
        self.name= name
        self.age= age
        self.gender=gender
        self.adderss= address
    def nik(self):
            return f"{self.name} {self.age} {self.gender} {self.adderss}"
class stdent(person):
    def __init__ (self,name, age,gender,address,student_id,course):                                                                                 
       
        super().__init__(name, age,gender,address)                                                                                                                                                   
        self.student_id= student_id 
        self.course= course

    def nik(self):
            return f"{self.name} {self.age} {self.gender} {self.adderss} {self.student_id} {self.course}"


a= person("nikhil",22,"male","hyd") 
print (a.nik())
a= stdent("nikhil",22,"male","hyd" ,"5557856","jsd")
print (a.nik())

