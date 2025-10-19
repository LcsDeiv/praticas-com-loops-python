while True:
    print ('-'*33)
    print ('   Inicio de Cadastro - Python   ')
    print ('-'*33)
    nome_completo = input("Informe seu nome completo:").strip()
    lista_nome = nome_completo.split()

    if len(lista_nome) <2:   #Está função que criei obriga o úsuario preencher o nome + sobrenome antes de prosseguir com a validação de login.
        
        print('[ERRO]Você deve informar ao menos o nome + sobrenome')
        print('Tente novamente!')
    else:
        print('Sucesso! Agora vamos validar o login.')
        break
    
    
while True:
    print ('-'*21)
    print ('   Validação Login')
    print ('-'*21)


    nome_usuario = input("Informe o nome de usuario:").strip()
    senha = input("Informe a senha do usuário:").strip()

    if nome_usuario == senha:
        print('Inválido!  Usuário e Senha não podem ter dados iguais ')
        print('Tente novamente com usuário ou senha diferente')
        
    
    else:
        print(f'Sucesso! Usuário: {nome_usuario} Senha: (oculta): {'*'*len(senha)} Válidos')
        print(f'Seja Bem-Vindo, {nome_completo}')
        break
