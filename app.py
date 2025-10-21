import os

def exibir_nome_do_programa():
    print('Sabor Express\n') 

def exibir_opcoes():
    print ('1. Cadastrar restaurante') 
    print ('2. Listar restarurantes') 
    print ('3. Ativar restaurante') 
    print ('4. Sair\n')

def finalizar_app():
    os.system('cls')
    print('Finalizando o app')

def escolher_opcao():
    opcao_escolida = int(input('Escolha uma opção: '))

    if opcao_escolida == 1: 
        print('Cadastrar restaurante')
    elif opcao_escolida == 2:
        print('Listar restaurantes')
    elif opcao_escolida == 3:
        print('Ativar restaurantes')
    else:
        finalizar_app()

def main():
    exibir_nome_do_programa()
    exibir_opcoes()
    escolher_opcao()

if __name__ == '__main__':
    main()