#Programa para automatizar notas, medias e situação do aluno
alunos = []
notas_alunos = []

#Função para calcular a média de uma tupla de notas
def calcular_media(notas):
    return sum(notas) / len(notas)

#Solicita o nome dos alunos
for i in range(3): #looping de 3x recebe o nome de 3 alunos
    nome = input(f"Digite o nome do {i + 1}º aluno: ") 
    alunos.append(nome) #Acrescenta o nome na lista alunos

    #Solicita as notas e armazena numa tupla -- dentro do looping
    nota1 = float(input(f"Digite a 1ª nota de {nome}: "))
    nota2 = float(input(f"Digite a 2ª nota de {nome}: "))
    nota3 = float(input(f"Digite a 3ª nota de {nome}: "))
        
    notas = (nota1, nota2, nota3) #Criando uma variavel para armazenar as notas numa tupla
    notas_alunos.append(notas) #Acrescenta as notas em tuplas na lista de notas dos alunos

#Exibição dos resultados
print("\nResultados: ")
for i in range(len(alunos)):
    media = calcular_media(notas_alunos[i])
    situacao = "Aprovado" if media >= 6.5 else "Reprovado"
    print(f"Aluno: {alunos[i]} / Notas: {notas_alunos[i]} / Média: {media:.2f} / Situação: {situacao}")

