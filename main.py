# Dicionário global para os testes que chamam a função com apenas 1 argumento
tarefas = {}

def adicionar_tarefa(nome, tarefas_param=None):
    # Se o teste passar o dicionário como argumento, usa ele. 
    # Caso contrário, usa o global 'tarefas'.
    target = tarefas_param if tarefas_param is not None else tarefas
    
    if nome in target:
        return "Essa tarefa já existe."
    else:
        target[nome] = False
        return f"Tarefa '{nome}' adicionada com sucesso!!"

def listar_tarefas(tarefas_param=None):
    target = tarefas_param if tarefas_param is not None else tarefas
    if not target:
        return "Nenhuma tarefa cadastrada."
    
    resultado = ["Lista de tarefas"]
    for nome, concluida in sorted(target.items()):
        status = " ✅ Concluída" if concluida else "❌ Não concluída"
        resultado.append(f" {nome}: {status}")
    return "\n".join(resultado)

def remover_tarefa(nome, tarefas_param=None):
    target = tarefas_param if tarefas_param is not None else tarefas
    if nome in target:
        del target[nome]
        return f"Tarefa '{nome}' removida com sucesso!"
    return "Erro: Tarefa não encontrada."

def marcar_concluida(nome, tarefas_param=None):
    target = tarefas_param if tarefas_param is not None else tarefas
    if nome in target:
        target[nome] = True
        return f"Tarefa '{nome}' marcada como concluída!"
    return "Erro: Tarefa não encontrada."

def exibir_menu():
    return """
--- MENU DE TAREFAS ---
1. Adicionar Tarefa
2. Listar Tarefas
3. Remover Tarefa
4. Marcar como Concluída
5. Sair
-----------------------"""

def main():
    while True:
        print(exibir_menu())
        opcao = input("Digite a opção desejada: ").strip()

        if opcao == "1":
            nome = input("Digite o nome da tarefa: ")
            print(adicionar_tarefa(nome))
        elif opcao == "2":
            print(listar_tarefas())
        elif opcao == "3":
            nome = input("Digite o nome da tarefa que quer remover: ")
            print(remover_tarefa(nome))
        elif opcao == "4":
            nome = input("Digite o nome da tarefa que quer concluir: ")
            print(marcar_concluida(nome))
        elif opcao == "5":
            print("Saindo...")
            break
        else:
            print("Opção inválida")

if __name__ == "__main__":
    main()