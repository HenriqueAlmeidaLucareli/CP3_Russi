temperaturas = [[28, 31, 34, 33], [25, 27, 29, 28], [32, 35, 36, 34], [24, 26, 25, 27]]
print(temperaturas)

#  Calcule a média de temperatura de cada sala. 
media=[]
soma=0
for i in temperaturas:
    soma=0
    for j in i:
        soma+=j
    media.append(soma/len(temperaturas))
        

print(media)

#  Identifique quantas vezes cada sala registrou temperatura maior ou igual a 33. 
critico=[]
count=0
for i in temperaturas:
    count=0
    for j in i:
        if(j>=33):
            count+=1
    critico.append(count)
        
print(critico,'\n')

sala=0
max=0
posicao=0
for i in range(len(temperaturas)):
    for j in range(len(critico)):
        if(max<critico[j]):
            max=critico[j]
            posicao=j+1
    sala+=1
    print('Sala',sala)
    print('Media: ',media[i])
    print('Registros criticos: ',critico[i])
    print('======================================\n')
print('Sala com maior risco: Sala', posicao)