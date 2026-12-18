# Name: Priyansh Sahu | Roll No: RU-25-11039 | Unit: 3 | Question: 3.2
class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id} | {self.name} | {self.department} | Rs. {self.calculate_salary():.2f}"

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra, self.da, self.bonus = hra, da, bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours = hourly_rate, hours

    def calculate_salary(self):
        return self.hourly_rate * self.hours

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.stipend, self.attendance_factor = stipend, attendance_factor

    def calculate_salary(self):
        return self.stipend * self.attendance_factor

employees = [
    FullTimeEmployee("E101", "Aarav", "IT", 30000, 6000, 3000, 5000),
    PartTimeEmployee("E102", "Diya", "HR", 500, 40),
    Intern("E103", "Kabir", "AI", 12000, 0.9),
    FullTimeEmployee("E104", "Meera", "Finance", 28000, 5500, 2800, 4000)
]

print("MONTHLY PAYROLL REPORT")
print("-" * 65)
for employee in employees:
    print(employee.display_info())
print("-" * 65)
print("Total monthly expenditure: Rs.", round(sum(e.calculate_salary() for e in employees), 2))
