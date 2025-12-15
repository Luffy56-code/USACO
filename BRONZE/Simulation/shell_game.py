shell_at_pos = [i for i in range(3)]
counter = [0 for _ in range(3)]

n = int(input("Enter N: "))

for i in range(n):
    a = int(input("Enter a: "))
    b = int(input("Enter b: "))
    g= int(input("Enter g: "))
    
    shell_at_pos[a-1],shell_at_pos[b-1] = shell_at_pos[b-1],shell_at_pos[a-1]
    
    counter[shell_at_pos[g-1]]+=1
print(max(counter))