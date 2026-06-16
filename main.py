aluno= input('Informe o nome do aluno(a):')
cham= int(input('Informe o número de chamada:'))

num1 = float(input('Digite a nota 1:'))
num2 = float(input('Digite a nota 2:'))

med= (num1+num2)/2

if med <= 6:
    print(f'ALUNO: {aluno} - NÚMERO DE CHAMADA: {cham} - MÉDIA: {med} - REPROVADO')
else:
    print(f'ALUNO: {aluno} - NÚMERO DE CHAMADA: {cham} - MÉDIA: {med} - APROVADO')
    
print('Fim do Programa')  
    
