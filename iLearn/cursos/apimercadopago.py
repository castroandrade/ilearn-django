import mercadopago
import environ

env = environ.Env()
environ.Env.read_env()

# Configurar SDK do Mercado Pago
MERCADO_PAGO_TOKEN = env("MERCADO_PAGO_ACCESS_TOKEN")
sdk = mercadopago.SDK(MERCADO_PAGO_TOKEN)

def gerar_link_pagamento(carrinho):
    # Criar a lista de itens para a preferência
    items = [
        {
            "id": curso_id,
            "title": item['nome'],
            "quantity": item['quantidade'],
            "unit_price": float(item['preco']),
            "currency_id": "BRL",
        }
        for curso_id, item in carrinho.items()
    ]

    preference_data = {
        "items": items,
        "back_urls": {
            "success": "https://ilearn.uno/cursos/compraautorizada/",
            "failure": "https://ilearn.uno/cursos/compranegada/",
            "pending": "https://ilearn.uno/cursos/compranegada/"
        },
        "auto_return": "all"
    }

    # Criar a preferência de pagamento
    preference_response = sdk.preference().create(preference_data)
    
    if preference_response['status'] != 201:
        print("Erro ao criar a preferência de pagamento:", preference_response)
        raise ValueError("Erro ao criar a preferência de pagamento")

    preference = preference_response["response"]
    return preference["init_point"]  # Retorna o link para o pagamento


    
    
     

