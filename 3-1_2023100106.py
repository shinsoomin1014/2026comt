num = input('2진수 입력: ')
num = float(num)

part100 = int(num//100)*2**2
part10 = int((num//10)%10)*2
part1 = int(num%10)
part01 = (float(int(((num*100)//10)%10)))*2**(-1)
part001 = (float(int((num*100)%10)))*2**(-2)


print('변환된 10진수: %.2f' %(part100+part10+part1+part01+part001))