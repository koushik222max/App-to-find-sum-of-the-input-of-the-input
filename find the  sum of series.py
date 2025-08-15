n=int(input('Enter the no.of series:'))
a=[]
total=0
for i in range(1,n+1):
    a.append(1/i**2)
total=sum(a)

print('The total of the series:',round(total,2))
    
    
