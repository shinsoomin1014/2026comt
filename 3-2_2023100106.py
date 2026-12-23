num = input('n*n*n에서 n의 값 입력:')
num = int (num)


whole = num**3
side = 6*num**3
hide = 6*num**2*(num-1)
sticker = side-hide

print(num,'*',num,'*',num,'로 구성된 큐브의 전체 개수는',whole,'개 입니다.')
print(num,'*',num,'*',num,'로 구성된 큐브의 전체 조각의 면수는',side,'개 입니다.')
print(num,'*',num,'*',num,'로 구성된 큐브의 숨겨진 조각의 면수는는',hide,'개 입니다.')
print(num,'*',num,'*',num,'로 구성된 큐브의 보이는 면에 스티커를 붙이기 위한 스티커의 개수는',sticker,'개 입니다.')


