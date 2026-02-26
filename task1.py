base_salary = 500000
tax_rate = 0.13
bonus = 50000
employee_name = "Aidar"

gross_salary = base_salary + bonus
tax_amount = gross_salary * tax_rate
net_salary = gross_salary - tax_amount

print(f"Сотрудник: {employee_name}")
print(f"Зарплата до налогов: {gross_salary} тенге")
print(f"Налог (13%): {tax_amount} тенге")
print(f"К выплате: {net_salary} тенге")

print(f"\nТип base_salary: {type(base_salary)}")
print(f"Тип tax_rate: {type(tax_rate)}")
print(f"Тип net_salary: {type(net_salary)}")

salary_str = str(net_salary)
print(f"Тип salary_str: {type(salary_str)}")

thousands = int(net_salary) // 1000
print(f"\nЦелых тысяч в зарплате: {thousands}")