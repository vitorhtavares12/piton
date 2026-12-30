l = []
n = 30

 
print("Escolha uma regra (1, 2, 3, 4 ou 5)")
rule = int(input())
for _ in range(n):
    l.append(0)
        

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
    if left == 0:
        l_a = 1
    elif left != 0:
        l_a = 0
def rule4():
    global l_a, mid
    if (left + right + mid) % 2 == 0:
        l_a = 0
    else:
        l_a = 1
def rule5():
    global l_a, mid
    if round(left / right) == 0:
        l_a = 0
    else:
        l_a = 1


while var-1 < 200:
    for x in range(len(l)):
    
        left = l[x - 1] if x > 0 else 0
        right = l[x + 1] if x < len(l) - 1 else 0

        callrule()
    
        
        result.append(l_a)

    print(str(result).replace("1", "█").replace("0", " "))
    
    l=result
    result=[]
    var += 1
