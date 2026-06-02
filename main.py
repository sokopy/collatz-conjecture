from sys import argv

def f(x:int):
    if x<1 or int(x)!=x:
        raise ValueError('Parameter "x" must be an integer greater than 0')
    if x%2:
        num = int(3*x+1)
        op = '3x+1'
    else:
        num = int(x/2)
        op = 'x/2'
    return {'num':num, 'op':op}

n = int(input('Number to evaluate: '))
i = 1
ec = 0
oc = 0

while n!=1:
    res = f(n)
    if res['op'] == '3x+1': oc+=1
    else: ec +=1
    print(f'{i}. f({n}) = {res["op"]} = {res["num"]}')
    n=res['num']
    i+=1

print(f'\nOperation 3x+1 evaluated {oc} times\nOperation x/2 evaluated {ec} times')
