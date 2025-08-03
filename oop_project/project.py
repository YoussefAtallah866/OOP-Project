import datetime 
class Person:
    def __init__(self, name, money, mood='happy', healthRate=100):
        self.name = name
        self.money = money
        self.mood = mood
        if isinstance(healthRate, str): 
            healthRate = int(healthRate)

        if 0 <= healthRate <= 100:
            self.healthRate = healthRate
        else:
            print("Invalid Health Rate. Setting to 100.")
            self.healthRate = 100

    def sleep(self, hours):
        if hours == 7:
            self.mood = 'happy'
        elif hours < 7:
            self.mood = 'tired'
        else:
            self.mood = 'Lazy'
        print(f"This person slept for {hours} hours and we can say he is {self.mood}.")

    def eat(self, meals):
        if meals == 3:
            self.healthRate = 100
        elif meals == 2:
            self.healthRate = 75
        elif meals == 1: 
            self.healthRate = 50
        else:
            print("Invalid number of meals. Health Rate unchanged.")
        print(f"{self.name} ate {meals} meals. Health Rate is now: {self.healthRate}%.")


    def buy(self, items):
        cost = items * 10
        if self.money >= cost:
            self.money = self.money - cost
            print(f"The person named {self.name} bought {items} item(s) and currently has {self.money} left.")
        else:
            print("This person does not have enough money.")

class Employee(Person):
    def __init__(self, name, money, mood, healthRate, id, car, email, salary, distanceToWork):
        super().__init__(name, money, mood, healthRate)
        self.id = id
        self.car = car
        self.email = email
        self.salary = salary
        self.distanceToWork = distanceToWork

    def work(self, hours):
        if hours == 8:
            self.mood = 'happy'
        elif hours < 8:
            self.mood = 'lazy'
        else:
            self.mood = 'tired'
        print(f"This person's mood is now {self.mood}.")

    def drive(self, distance, velocity):
        if self.car:
            print(f"{self.name} drives his car {self.car.name}.")
            self.car.run(distance, velocity)
        else:
            print(f"{self.name} does not have a car to drive.")

    def refuel(self, gas_amount=100):
        if self.car:
            new_fuel_rate = self.car.fuelRate + gas_amount 
            if new_fuel_rate > 100:
                new_fuel_rate = 100
            self.car.fuelRate = new_fuel_rate
            print(f"The car of {self.name} ({self.car.name}) was refueled. New fuel rate: {self.car.fuelRate}%.")
        else:
            print(f"{self.name} does not have a car to refuel.")

    def send_mail(self, to, subject, body):
        print(f"Sending an email from {self.email} to {to}:")
        print(f"  Subject: {subject}")
        print(f"  Body: {body}\n")

class Car:
    def __init__(self, name, fuel_rate, velocity):
        self.name = name
        if 0 <= fuel_rate <= 100:
            self.__fuelRate = fuel_rate 
        else:
            print("Wrong fuel rate. Setting to 50.")
            self.__fuelRate = 50

        if 0 <= velocity <= 200:
            self.__velocity = velocity 
        else:
            print("Wrong value for velocity. Setting to 0.")
            self.__velocity = 0

    @property
    def fuelRate(self): 
        return self.__fuelRate

    @fuelRate.setter
    def fuelRate(self, value): 
        if 0 <= value <= 100:
            self.__fuelRate = value
        else:
            print("Wrong fuel rate. Value not updated.") 

    @property
    def velocity(self):
        return self.__velocity

    @velocity.setter
    def velocity(self, value):
        if 0 <= value <= 200:
            self.__velocity = value
        else:
            print("Wrong velocity value. Value not updated.") 

    def run(self, distance, initial_velocity=None):
        if initial_velocity is not None:
            self.velocity = initial_velocity
        if self.fuelRate == 0: 
            print(f"{self.name} cannot move, fuel is empty!")
            self.stop(distance_remaining=distance)
            return
        print(f"{self.name} starts moving with speed {self.velocity} km/h.")
        
        distance_covered = 0
        while distance_covered < distance and self.fuelRate > 0: 
            segment_distance = min(10, distance - distance_covered)
            fuel_needed_percentage = (segment_distance / 10) * 10

            if self.fuelRate >= fuel_needed_percentage: 
                self.fuelRate -= fuel_needed_percentage 
                distance_covered += segment_distance
                print(f"  > Covered {segment_distance:.2f} km. Fuel remaining: {self.fuelRate:.2f}%. Distance covered: {distance_covered:.2f}/{distance} km.")
            else:
                can_run_distance = (self.fuelRate / 10) * 10 
                distance_covered += can_run_distance
                print(f"  > Covered {can_run_distance:.2f} km. Ran out of fuel!")
                self.fuelRate = 0 
                break
        remaining_distance = distance - distance_covered
        self.stop(distance_remaining=remaining_distance)

    def stop(self, distance_remaining=0):
        self.velocity = 0
        if distance_remaining <= 0:
            print(f"{self.name}: Arrived at destination!")
        else:
            print(f"{self.name}: Stopped. {distance_remaining:.2f} km remaining to destination.")
        print(f"Current velocity: {self.velocity} km/h.")

class Office:
    employeesNum = 0

    def __init__(self, name):
        self.name = name
        self.employees = []

    @classmethod
    def change_emps_num(cls, num):
        cls.employeesNum = num
        print(f"Total employees in all offices updated to: {cls.employeesNum}.")

    def get_all_employees(self):
        return self.employees
    def get_employee(self, emp_id):
        for emp in self.employees:
            if emp.id == emp_id:
                return emp
        print(f"Employee with ID {emp_id} not found in {self.name} office.")
        return None

    def hire(self, employee_obj): 
        if isinstance(employee_obj, Employee): 
            self.employees.append(employee_obj)
            Office.employeesNum += 1
            print(f"{employee_obj.name} (ID: {employee_obj.id}) has been hired at {self.name}.")
        else:
            print("Only Employee objects can be hired.")

    def fire(self, emp_id):
        employee_to_fire = None
        for emp in self.employees:
            if emp.id == emp_id:
                employee_to_fire = emp
                break
        
        if employee_to_fire:
            self.employees.remove(employee_to_fire)
            Office.employeesNum -= 1
            print(f"{employee_to_fire.name} (ID: {employee_to_fire.id}) has been fired from {self.name}.")
            return True
        else:
            print(f"Employee with ID {emp_id} not found in {self.name} to fire.")
            return False

    def deduct(self, emp_id, deduction_amount):
        employee = self.get_employee(emp_id)
        if employee:
            employee.salary -= deduction_amount
            print(f"Deducted {deduction_amount} L.E. from {employee.name}'s salary. New salary: {employee.salary} L.E.")
        else:
            print(f"Could not deduct. Employee with ID {emp_id} not found.")

    def reward(self, emp_id, reward_amount):
        employee = self.get_employee(emp_id)
        if employee:
            employee.salary += reward_amount
            print(f"Rewarded {reward_amount} L.E. to {employee.name}'s salary. New salary: {employee.salary} L.E.")
        else:
            print(f"Could not reward. Employee with ID {emp_id} not found.")

    def check_lateness(self, emp_id, move_hour):
        employee = self.get_employee(emp_id)
        if employee:
            target_hour = 9 

            is_late = Office.calculate_lateness(target_hour, move_hour, employee.distanceToWork, employee.car.velocity if employee.car else 60)
            
            if is_late:
                self.deduct(emp_id, 10)
                print(f"{employee.name} (ID: {emp_id}) is late.")
            else:
                self.reward(emp_id, 10)
                print(f"{employee.name} (ID: {emp_id}) is not late.")
        else:
            print(f"Cannot check lateness. Employee with ID {emp_id} not found.")

    @staticmethod
    def calculate_lateness(target_hour, move_hour, distance, velocity):
        if velocity <= 0:
            return True

        travel_time_hours = distance / velocity
        travel_time_minutes = travel_time_hours * 60

        start_time = datetime.datetime.strptime(f"{move_hour}:00", "%H:%M")
        arrival_time = start_time + datetime.timedelta(minutes=travel_time_minutes)

        target_arrival_dt = datetime.datetime.strptime(f"{target_hour}:00", "%H:%M")

        if arrival_time > target_arrival_dt:
            print(f"Calculated arrival time: {arrival_time.strftime('%H:%M')}. Target: {target_arrival_dt.strftime('%H:%M')}.")
            return True
        else:
            print(f"Calculated arrival time: {arrival_time.strftime('%H:%M')}. Target: {target_arrival_dt.strftime('%H:%M')}.")
            return False




fiat128 = Car(name="Fiat128", fuel_rate=80, velocity=60)
samy = Employee(id=1, name="Samy", money=1000, mood="happy", healthRate=100,
                car=fiat128, email="samy@iti.com", salary=5000, distanceToWork=20)
iti_office = Office(name="ITI Smart Village Office")

print("\n------- Samy-------------")
print()

samy.eat(3)
samy.sleep(7)
samy.work(8)
samy.buy(2)
samy.drive(samy.distanceToWork, 50)
samy_start_move_hour = 8
iti_office.check_lateness(samy.id, samy_start_move_hour)
samy.refuel(20)
iti_office.hire(samy)
all_employees = iti_office.get_all_employees()
print(f"\nEmployees in {iti_office.name}:")
for emp in all_employees:
    print(f" - {emp.name} (ID: {emp.id}, Salary: {emp.salary})")
iti_office.deduct(samy.id, 100)
iti_office.reward(samy.id, 50)
print(f"\nTotal employees across all offices (Class Variable): {Office.employeesNum}")
Office.change_emps_num(5)
print(f"Total employees after change_emps_num: {Office.employeesNum}")

        