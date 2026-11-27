def limpa_tela():
    import os
    os.system('cls')
 
def main():
    print("Sistema inicializado com sucesso...")
 
    produto = {
        "codigo": "K003",
        "nome": "moto",
        "preco": 70.00,
        "quantidade": 2,
        "categoria": "automovel"
    }
 
    print("Código:", produto["codigo"])
    print("Nome:", produto["nome"])
    print("Preço:", produto["preco"])
    print("Quantidade:", produto["quantidade"])
    print("Categoria:", produto["categoria"])
 
limpa_tela()
main()