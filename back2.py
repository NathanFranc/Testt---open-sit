
#Config.usuario e senha backend

usuario_correto = 'apollo'
senha_correta = '123'

usuario = input(f'Digite o usuario: ')
usuario_esta_correto = usuario == usuario_correto
senha_esta_correta = input(f'Senha: ') == senha_correta
 
if usuario_esta_correto and senha_esta_correta:
    print(f'Acesso liberado, seja bem vindo {usuario}!')
if usuario_esta_correto and not senha_esta_correta:
    print(f'Acesso negado, senha incorreta para o usuario {usuario}')
if not usuario_esta_correto:
    print(f'Usuario {usuario} não cadastrado no sistema')