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

def menu ():
  valor = 0

  print("|-------------------------|")
  print("|Menu\n")
  print("| Digite 1 - Adicionar filme\n")
  print("| Digite 2 - Editar filme\n")
  print("| Digite 3 - Listar (titulo, ano, diretor)(crie um submenu)\n")
  print("| Digite 4 - Buscar filme por titulo\n")
  print("| Digite 5 - Alugar filme\n")
  print("| Digite 6 - Devolver filme\n")
  print("| Digite 7 - Sair")

  valor = int(input(""))

  return valor

def submenu():
  print("|--------------------------------|")
  print("")


def addfilme():

  novo_filme = {}

  print("Formulario de cadastro de filme")
  print("Preencha dos os campos para cadastra o filme\n")

  titulo = input("Digite um nome do filme:")
  diretor = input("Digite um Diretor do filme:")
  ano = input("Digite um ano do filme:")
  status = input("Digite um Stauts do filme:")

  novo_filme = {"titulo": titulo, "diretor": diretor, "ano": ano, "status": status}

  filmes.append(novo_filme)

  print("Filme add com sucesso!")

def listarFilme():

  print("| Lista de filmes cadastrada |")

  for lista in filmes:
    for chave, valor in lista.items():
      print(f'{chave}: {valor}')

  print("|-----------------------------|")
  print("\n")
  print("\n")
  print("\n")

def buscarfilme():
  titulo = input("Digite o nome do filme")




def teste():
  codigo = int(input("digite o codigo do filme"))

  print("Filme selecionado")

  filme = filmes[codigo]

  for chave, valor in filme.items():
    print(f'{chave}: {valor}')

  return codigo

def editarfilme():
  print("editar filme cadastrado")

  codigo = teste()

  print("Gostaria de editar esse filme?")
  print("Digite 1 - Sim")
  print("Digite 2 - Nao")
  print("Digite 0 - Sair")

  valor = int(input(""))

  if valor == 1:
    titulo = input("Digite um nome do filme:")
    diretor = input("Digite um Diretor do filme:")
    ano = input("Digite um ano do filme:")
    status = input("Digite um Stauts do filme:")

    filmes[codigo]["titulo"] = titulo
    filmes[codigo]["diretor"] = diretor
    filmes[codigo]["ano"] = ano
    filmes[codigo]["status"] = status
  elif valor == 2:
    pass
  elif valor == 0:
    pass
  else:
    print("opcao nao encontrada")

  print("filme editado com sucesso!")
def buscarfilme():
  pass

def alugarfilme():
  pass

def devolverfilme():
  pass

def main():

  valor = menu()

  while True:

      if valor == 1:
        addfilme()
      elif valor == 2:
        editarfilme()
      elif valor == 3:
        listarFilme()
      elif valor == 4:
        pass
      elif valor == 5:
        pass
      elif valor == 6:
        pass
      elif valor == 7:
        pass

      valor = menu()

if __name__ == "__main__":
  main()

