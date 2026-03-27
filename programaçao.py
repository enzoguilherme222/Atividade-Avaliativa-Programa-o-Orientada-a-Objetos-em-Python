import os

class Produto:
    """Classe que representa um item do cardápio."""
    def __init__(self, nome, preco, categoria):
        self.nome = nome
        self.preco = preco
        self.categoria = categoria

class Pedido:
    """Classe que gerencia o consumo de uma mesa específica."""
    def __init__(self, numero_mesa):
        self.mesa = numero_mesa
        self.itens = []
        self.__total = 0.0
        self.status = "Aberto"
        self.forma_pagamento = None # Novo atributo

    def adicionar_item(self, produto):
        self.itens.append(produto)
        self.__total += produto.preco
        print(f"\n[OK] {produto.nome} (R$ {produto.preco:.2f}) adicionado à mesa {self.mesa}.")

    def obter_total(self):
        return self.__total

    def mostrar_extrato(self):
        print(f"\n{'='*30}")
        print(f"EXTRATO DA MESA {self.mesa}")
        print(f"{'='*30}")
        if not self.itens:
            print("Nenhum item consumido ainda.")
        else:
            for item in self.itens:
                print(f"- {item.nome:<15} R$ {item.preco:>6.2f}")
        print(f"{'-'*30}")
        print(f"TOTAL: R$ {self.__total:>18.2f}")
        if self.forma_pagamento:
            print(f"PAGO VIA: {self.forma_pagamento}")
        print(f"STATUS: {self.status}")
        print(f"{'='*30}")

class Restaurante:
    """Classe de controle que gerencia o cardápio e o fluxo do sistema."""
    def __init__(self):
        self.cardapio = [
            Produto("X-Burguer", 25.90, "Lanche"),
            Produto("X-Salada", 22.50, "Lanche"),
            Produto("Batata G", 18.00, "Porção"),
            Produto("Refrigerante", 7.00, "Bebida"),
            Produto("Suco Natural", 9.50, "Bebida"),
            Produto("Pudim", 12.00, "Sobremesa")
        ]

    def exibir_cardapio(self):
        print(f"\n{'*'*10} CARDÁPIO {'*'*10}")
        for i, p in enumerate(self.cardapio):
            print(f"[{i}] {p.nome:<15} ({p.categoria}) - R$ {p.preco:.2f}")
        print(f"{'*'*31}")

def main():
    sistema = Restaurante()
    
    print("--- SISTEMA DE GESTÃO DE LANCHONETE ---")
    
    # Validação para aceitar apenas números na comanda
    while True:
        num_mesa = input("Informe o número da mesa/comanda: ")
        if num_mesa.isdigit():
            break
        print("[ERRO] Use apenas números para a identificação.")
    
    meu_pedido = Pedido(num_mesa)

    while True:
        print(f"\nMesa atual: {meu_pedido.mesa}")
        print("1. Ver Cardápio")
        print("2. Lançar Item")
        print("3. Ver Extrato Atual")
        print("4. Finalizar Pedido e Pagar")
        
        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":
            sistema.exibir_cardapio()
        
        elif opcao == "2":
            sistema.exibir_cardapio()
            try:
                indice = int(input("Digite o código do produto: "))
                if 0 <= indice < len(sistema.cardapio):
                    produto_clicado = sistema.cardapio[indice]
                    meu_pedido.adicionar_item(produto_clicado)
                else:
                    print("\n[ERRO] Código de produto inexistente!")
            except ValueError:
                print("\n[ERRO] Digite apenas números inteiros.")

        elif opcao == "3":
            meu_pedido.mostrar_extrato()

        elif opcao == "4":
            if not meu_pedido.itens:
                print("\n[!] Não é possível finalizar um pedido vazio.")
                continue

            # --- NOVO: Fluxo de Pagamento ---
            print("\nFORMA DE PAGAMENTO:")
            print("1. Dinheiro")
            print("2. Cartão de Crédito")
            print("3. Cartão de Débito")
            print("4. Pix")
            
            escolha_pgto = input("Escolha a forma de pagamento: ")
            
            opcoes_pgto = {
                "1": "Dinheiro",
                "2": "Cartão de Crédito",
                "3": "Cartão de Débito",
                "4": "Pix"
            }
            
            meu_pedido.forma_pagamento = opcoes_pgto.get(escolha_pgto, "Não especificado")
            meu_pedido.status = "Finalizado / Pago"
            
            meu_pedido.mostrar_extrato()
            print("\nConta encerrada com sucesso!")
            break
        
        else:
            print("\n[!] Opção inválida.")

if __name__ == "__main__":
    main()