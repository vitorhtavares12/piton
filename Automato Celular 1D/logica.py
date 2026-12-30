l = []
n = 90

 
matriz = []
li =[]

print("Escolha uma regra (1, 2, 3, 4 ou 5)")
#rule = int(input())
for _ in range(n):
    l.append(0)
        
matriz = []
mid = len(l)//2
l[mid]=1    

result = []
var = 0

print(l)

def callrule():
    global rule
    try:
        if rule == 1: rule1()
        elif rule == 2: rule2()
        elif rule == 3: rule3()
        elif rule == 4: rule4()
        elif rule == 5: rule5()
        
    except: pass
def rule1():
    global l_a
    if left == right:
        l_a = 0
    elif left != right:
        l_a = 1
def rule2():
    global l_a
    if left == 0:
        l_a = 1
    elif left != 0:
        l_a = 0

def rule3():
    global l_a
    if left == 0 and right == 1:
        l_a = 0
    elif left == 1:
        l_a = 1
    else:
        l_a = 1
def rule4():
    global l_a, mid
    if (left + right + mid) % 2 == 0:
        l_a = 0
    else:
        l_a = 1
def rule5():
    global l_a, mid
    if right == 0:  # não dá para dividir por zero
        l_a = left  # 1/0 conta como 1, e 0/0 como 0
    elif round(left / right) == 0:
        l_a = 1
    else:
        l_a = 1
j = 0
def proxima_geracao():
    global right, left, j, l, result, var

    j+=1

    if True:
        for x in range(len(l)):
        
            left = l[x - 1] if x > 0 else 0
            right = l[x + 1] if x < len(l) - 1 else 0

            callrule()
        
            
            result.append(l_a)
        
        l=result

        matriz.append(result)

        result=[]
        var += 1

    
