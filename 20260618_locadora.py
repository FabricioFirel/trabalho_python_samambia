# 1. Locadora de Filmes
# Crie um programa para gerenciar locadora de filmes. Cada filme será representado por um dicionário com as chaves: "titulo", "diretor", "ano" e "status" ("locado" ou "disponível").
# O menu terá as seguintes opções:
# - Adicionar filme
# - Editar filme
# - Listar (titulo, ano, diretor)(crie um submenu)
# - Buscar filme por titulo
# - Alugar filme
# - Devolver filme
# - Sair

filmes = [
    {"titulo": "Duna: Parte Dois", "diretor": "Denis Villeneuve", "ano": 2024, "status": "Disponível"},
    {"titulo": "Oppenheimer", "diretor": "Christopher Nolan", "ano": 2023, "status": "Disponível"},
    {"titulo": "Barbie", "diretor": "Greta Gerwig", "ano": 2023, "status": "Disponível"},
]

def menu():
    print("\n|---------------------------------------------------|")
    print("| MENU LOCADORA                                     |")
    print("|---------------------------------------------------|")
    print("| 1 - Adicionar filme                               |")
    print("| 2 - Editar filme                                  |")
    print("| 3 - Listar filmes (Submenu)                       |")
    print("| 4 - Buscar filme por título                       |")
    print("| 5 - Alugar filme                                  |")
    print("| 6 - Devolver filme                                |")
    print("| 7 - Sair                                          |")
    print("|---------------------------------------------------|")
    
    try:
        return int(input("Escolha uma opção: "))
    except ValueError:
        return 0

def submenu_listar():
    print("\n|---------------------------------------------------|")
    print("| SUBMENU: LISTAR FILMES                            |")
    print("|---------------------------------------------------|")
    print("| 1 - Listar por Título                             |")
    print("| 2 - Listar por Ano                                |")
    print("| 3 - Listar por Diretor                            |")
    print("| 4 - Listar Todos os Detalhes                      |")
    print("| 5 - Voltar ao menu principal                      |")
    print("|---------------------------------------------------|")
    
    try:
        opcao = int(input("Escolha uma opção de listagem: "))
        print("")
        
        if opcao == 1:
            print("--- TÍTULOS DOS FILMES ---")
            for f in filmes:
                print(f"- {f['titulo']}")
        elif opcao == 2:
            print("--- ANOS DE LANÇAMENTO ---")
            for f in filmes:
                print(f"- {f['titulo']} ({f['ano']})")
        elif opcao == 3:
            print("--- DIRETORES ---")
            for f in filmes:
                print(f"- {f['titulo']} | Diretor: {f['diretor']}")
        elif opcao == 4:
            print("--- TODOS OS DETALHES ---")
            for f in filmes:
                print(f"Título: {f['titulo']} | Diretor: {f['diretor']} | Ano: {f['ano']} | Status: {f['status']}")
        elif opcao == 5:
            return
        else:
            print("Opção inválida.")
    except ValueError:
        print("Entrada inválida. Digite um número.")

def addfilme():
    print("\n--- Formulário de Cadastro de Filme ---")
    titulo = input("Digite o nome do filme: ").strip()
    diretor = input("Digite o Diretor do filme: ").strip()
    
    try:
        ano = int(input("Digite o ano do filme: "))
    except ValueError:
        print("Ano inválido! Cadastrado como 0.")
        ano = 0
        
    # O status inicial padrão deve ser Disponível
    novo_filme = {"titulo": titulo, "diretor": diretor, "ano": ano, "status": "Disponível"}
    filmes.append(novo_filme)
    print(f"Filme '{titulo}' adicionado com sucesso!")

def buscarfilme():
    print("\n--- Buscar Filme por Título ---")
    busca = input("Digite o título do filme (ou parte dele): ").strip().lower()
    encontrado = False
    
    for f in filmes:
        if busca in f['titulo'].lower():
            print(f"\nFilme Encontrado:\nTítulo: {f['titulo']}\nDiretor: {f['diretor']}\nAno: {f['ano']}\nStatus: {f['status']}\n")
            encontrado = True
            
    if not encontrado:
        print("Nenhum filme encontrado com esse título.")

def editarfilme():
    print("\n--- Editar Filme Cadastrado ---")
    busca = input("Digite o título exato do filme que deseja editar: ").strip().lower()
    
    filme_encontrado = None
    for f in filmes:
        if f['titulo'].lower() == busca:
            filme_encontrado = f
            break
            
    if filme_encontrado:
        print(f"\nFilme atual: {filme_encontrado['titulo']} ({filme_encontrado['ano']})")
        print("1 - Sim\n2 - Não")
        
        try:
            confirmar = int(input("Deseja mesmo editar este filme? "))
            if confirmar == 1:
                filme_encontrado["titulo"] = input("Novo título: ").strip()
                filme_encontrado["diretor"] = input("Novo diretor: ").strip()
                try:
                    filme_encontrado["ano"] = int(input("Novo ano: "))
                except ValueError:
                    print("Ano inválido. Mantendo o anterior.")
                
                print("Filme editado com sucesso!")
            else:
                print("Edição cancelada.")
        except ValueError:
            print("Opção inválida.")
    else:
        print("Filme não encontrado.")

def alugarfilme():
    print("\n--- Alugar Filme ---")
    busca = input("Digite o título do filme que deseja alugar: ").strip().lower()
    
    for f in filmes:
        if f['titulo'].lower() == busca:
            if f['status'].lower() == "disponível":
                f['status'] = "Locado"
                print(f"Sucesso! Você alugou o filme '{f['titulo']}'.")
                return
            else:
                print(f"O filme '{f['titulo']}' já está locado no momento.")
                return
    print("Filme não encontrado.")

def devolverfilme():
    print("\n--- Devolver Filme ---")
    busca = input("Digite o título do filme que deseja devolver: ").strip().lower()
    
    for f in filmes:
        if f['titulo'].lower() == busca:
            if f['status'].lower() == "locado":
                f['status'] = "Disponível"
                print(f"Sucesso! O filme '{f['titulo']}' foi devolvido e está disponível.")
                return
            else:
                print(f"O filme '{f['titulo']}' já está disponível na locadora.")
                return
    print("Filme não encontrado.")

def main():
    while True:
        valor = menu()

        if valor == 1:
            addfilme()
        elif valor == 2:
            editarfilme()
        elif valor == 3:
            submenu_listar()
        elif valor == 4:
            buscarfilme()
        elif valor == 5:
            alugarfilme()
        elif valor == 6:
            devolverfilme()
        elif valor == 7:
            print("Saindo do sistema... Até logo!")
            break
        else:
            print("Opção inválida! Tente novamente.")

if __name__ == "__main__":
    main()