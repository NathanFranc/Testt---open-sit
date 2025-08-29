
usuario_correto = 'apollo'
senha_correta = 'testt'

usuario = input(f"Digite seu usuario: ")
senha = input(f"Digite sua senha: ")

if usuario == usuario_correto:
    if senha == senha_correta:
     print(f"Acesso liberado, seja bem-vindo {usuario_correto} !")
    
    else:
        print(f"Senha incorreta para o usuario {usuario}.")
        
else:
    print(f"usuario {usuario} não cadastrado no sistema")