import calendar
month_mapper ={
    'january':1,
    'february':2,
    'march':3,
    'april':4,
    'may':5,
    'june':6,
    'july':7,
    'august':8,
    'september':9,
    'october':10,
    'november':11,
    'december':12
        
    }
year=int(input("enter year(e.g 2026):").strip())
month_input = input("enter a month (name or number e.g. 12 or december):").strip()

#convert user input into a numeric month value
if month_input.isdigit():
    month = int(month_input)
else:
    month = month_mapper[month_input.lower()]
    
print(f"\nthe calendar output is given below:")
print(calendar.month(year,month))
