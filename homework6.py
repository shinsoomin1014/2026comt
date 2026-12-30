#import random
#print (random.choice(['앞','뒤']))

age = int(input())

if age >= 16:
    print("야간 대여 가능")
    
    import random
    result = random.choice(['앞', '뒤'])
    print (result)    
    if result == '앞':
        print('당첨, 대여료 무료')
        
    else:
        print('꽝,1000원')
              

    
    
if 15>= age >= 10:
    isP = input()
    if isP == "O":
        print ("대여 가능")
    else:
        print("대여 불가능")
        
if age <= 9:
    print ("대여 불가능")
        