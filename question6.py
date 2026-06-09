#loop through base numbers from 2 to 12
for base_number in range(2,13):
    print("_"*30)
    print(f"{base_number}multiplication table:")
    #another separator for visual clarity
    print("="*30)
    
    #loop through multipliers from 1 to 12
    for multiplier in range(1,13):
        result = base_number*multiplier
        print(f"{base_number}*{multiplier}={result}")