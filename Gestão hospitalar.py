import time
#lista de pacientes
fila_pacientes = [
    {'nome': 'Rafael', 'idade': 18, 'sintomas': ['complexo de superioridade'], 'prioridade': 'normal'},
    {'nome': 'Austacio', 'idade': 40, 'sintomas': ['febre'], 'prioridade': 'normal'},
    {'nome': 'Epaminondas', 'idade': 73, 'sintomas': ['tosse', 'cansaço'], 'prioridade': 'alta'}
]
# setores do hospital
setores_hospital = [
    ['Triagem', [], []],
    ['Consulta', [], []],
]
# Verificar se o paciente pode ser priorizado pela idade do
pode_priorizar = lambda p: p['idade'] > 65 and p['prioridade'] == 'alta'
#funcao caso o usuario queira adicionar um paciente a lista
def adicionar_paciente():
    print('Cadastro de Paciente:')
    nome = input('Nome: ')
    while True:
        try:
            idade = int(input('Idade: '))
            break
        except ValueError:
            print('Por favor, insira um número válido para a idade.')
    sintomas = []
    print('Digite os sintomas do paciente (digite vazio para terminar):')
    while True:
        sintoma = input('- ')
        if sintoma == '':
            break
        sintomas.append(sintoma)
    prioridade = input('Prioridade (alta/normal): ').lower()
    while prioridade not in ['alta', 'normal']:
        prioridade = input('Por favor, insira "alta" ou "normal" para prioridade: ').lower()
    paciente = {
        'nome': nome,
        'idade': idade,
        'sintomas': sintomas,
        'prioridade': prioridade
    }
    fila_pacientes.append(paciente)
    print(f'Paciente {nome} adicionado à fila.\n')
#contage regressiva para chamar um paciente
def contagem_regressiva(tempo, nome_paciente):
    if tempo > 0:
        print(f'Chamando proximo paciente em {tempo}')
        time.sleep(1)
        contagem_regressiva(tempo - 1, nome_paciente)
    else:
        print(f'Atender paciente {nome_paciente}')
#funcao para chamar o proximo paciente com a contagem regressiva
def chamar_paciente():
    if len(fila_pacientes) == 0:
        print('Não há pacientes na fila.')
        return None
    for i, paciente in enumerate(fila_pacientes):
        if paciente['prioridade'] == 'alta' or paciente['idade'] > 65:
            contagem_regressiva(3, paciente['nome'])
            return fila_pacientes.pop(i)
    paciente = fila_pacientes.pop(0)
    contagem_regressiva(3, paciente['nome'])
    return paciente
#atualizar o horario de entrada e saida dos pacientes
def atualizar_horario(setor_nome, paciente, entrada, saida):
    for setor in setores_hospital:
        if setor[0] == setor_nome:
            setor[1].append((paciente['nome'], entrada))
            setor[2].append((paciente['nome'], saida))
            print(f'Horário atualizado para {paciente["nome"]} no setor {setor_nome}')
            break
#exibir a fila com os pacientes restantes
def exibir_fila():
    print('Fila de Pacientes:')
    for p in fila_pacientes:
        sintomas_str = ', '.join(p["sintomas"])
        print(f'Nome: {p["nome"]}, Idade: {p["idade"]}, Sintomas: [{sintomas_str}], Prioridade: {p["prioridade"]}')
    print()
#exibir a matriz de horarios dos setores
def exibir_matriz_horarios():
    print('Matriz de Horários:')
    for setor in setores_hospital:
        print(f'Setor: {setor[0]}')
        print('  Entradas:', setor[1])
        print('  Saídas:', setor[2])
    print()
#mostrar o relatório final para o ussuario
def exibir_relatorio():
    print('\nRelatório de Pacientes Atendidos:')
    for setor in setores_hospital:
        print(f'Setor: {setor[0]}')
        for entrada, saida in zip(setor[1], setor[2]):
            print(f'Paciente: {entrada[0]}, Entrada: {entrada[1]}, Saída: {saida[1]}')
    print()
#hora da verdade
print('sistema Fael para gestão hospitalar')

while True:
    print('pacientes na fila atualmente:')
    exibir_fila()
    escolha = int(input('Digite "1" para adicionar paciente, "2" para chamar próximo paciente, ou "3" para sair: '))
    if escolha == 1:
        adicionar_paciente()
        
    elif escolha == 2:
        paciente = chamar_paciente()
        if paciente:
            atualizar_horario('Triagem', paciente, '10:00', '10:30')
            atualizar_horario('Consulta', paciente, '10:30', '11:00')
    elif escolha == 3:
        print('Fechando o sistema')
        break
    else:
        print('favor digitar uma das opções')
if escolha !=3 or len(fila_pacientes) == 0:
    exibir_matriz_horarios()
    exibir_relatorio()
