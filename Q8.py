""" Create a base class Employee and a derived class Manager. Override a method to
include managerial incentives in salary computation. """


class Employee:
    def __init__(self, emp_id, name, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.base_salary = base_salary

    
    def compute_salary(self):
        return self.base_salary

   
    def display_info(self):
        print(f"Employee ID   : {self.emp_id}")
        print(f"Employee Name : {self.name}")
        print(f"Salary        : ₹{self.compute_salary():.2f}")


class Manager(Employee):
    def __init__(self, emp_id, name, base_salary, incentive):
       
        super().__init__(emp_id, name, base_salary)
        self.incentive = incentive

    def compute_salary(self):
        total_salary = self.base_salary + self.incentive
        return total_salary

    
    def display_info(self):
        print(f"Manager ID    : {self.emp_id}")
        print(f"Manager Name  : {self.name}")
        print(f"Base Salary   : ₹{self.base_salary:.2f}")
        print(f"Incentive     : ₹{self.incentive:.2f}")
        print(f"Total Salary  : ₹{self.compute_salary():.2f}")
        print("---------------------------------------")


#
emp1 = Employee(101, "Amit Sharma", 30000)
print("Employee Details:")
emp1.display_info()
print("---------------------------------------")


mgr1 = Manager(201, "Rajesh Bhushan", 50000, 15000)
print("Manager Details:")
mgr1.display_info()
