salarys = [150, 350, 700, 1200, 90]
for salary in salarys:
    print(salary)


total = 0
for salary in salarys:
    total += salary
    print("\nTotal Price:", total)

if total > 2000:
    print("epensive shopping")
else:
    print("friendly budget")
