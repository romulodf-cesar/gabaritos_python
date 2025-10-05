# crie um menu de opções
# match case

"""
append() : adicionar um elemento na lista
clear() : limpar a lista
count() : conta quantos elementos
extend(): insere uma liste em uma lista
index(): retorna o valor do índice
insert(pos,x)
remove()
reverse()
sort()

... entre outras

"""

# estrutura de condição ou seleção
# if
# if else
# if elif else
# match case

"""
Create (Criar)
Read (Ler/Visualizar)
Update (Atualizar/Editar)
Delete (Excluir/Deletar)    
"""

print("Sistema Barbearia")
clientes = []
cont = True
while cont:
    print("Sistema de Gerenciamento de Barbearia")
    print("1. Agendar Cliente")
    print("2. Visualizar Cliente")
    print("3. Atualizar Cliente")
    print("4. Cancelar Cliente")
    print("5. Sair")


    opcao = int(input("Digite a opção"))

    match opcao:
        case 1: 
            nome =input("Digite o seu nome")
            clientes.append(nome)
        case 5:
            cont = False
            

    print(clientes)
        
