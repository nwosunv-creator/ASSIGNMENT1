#storing rejected apps
rejected =[]
#temporarily storing all applicants before sorting
applicants =[]
#dic to store departments and their workers
departments = {
    'engineering':[],
    'admin': [],
    'customer':[],
    'security':[],
}
#collecting applicants
while True:
    name = input("enter a name or type 'stop' to finish:").strip()
    #stop condition
    if name =='stop':
        break
    # age and convert to number
    age = int(input("how old are you?:"))
    gender = input("what's your gender(male/female):").strip()
    #store applicants as a dictionary
    new_applicants = {
       'name ': name,
       'age':age,
       'gender':gender}
    applicants.append(new_applicants)
print('_'*37)
for person in applicants:
    name=person["name"]
    gender=person["gender"]
    age=person["age"]
    
    #verifying applicants age
    if age<18 or age>50:
        rejected.append(person)
        continue
    # assign departments 
    if gender.lower()=='male':
        if age<25:
            dept='customer care'
        elif age<45:
            dept='engineering'
        else:
            dept='security'
    else:
        if age<31:
            dept='customer care'
        else:
            dept='admin'
    # store in correct department
    departments[dept].append({
        "name": name,
        "gender":gender,
        "age":age,
        "department":dept
    })
       #display departments
       
    for dept, people in departments.item():
        print(f"\n{dept.upper()}:")
        for p in people:
            print(p["name"],p["gender"],p["age"],p["department"])
            
            print("\nrejected applicants:")
    for r in rejected:
        print(r["name"],r["gender"],r["age"])