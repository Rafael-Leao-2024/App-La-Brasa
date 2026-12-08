from app import create_app
from app.models import Pedido, ItemPedido

# Deletar itens de pedidos e pedidos

app = create_app()

with app.app_context():
    # Deletar todos os itens de pedidos
    ItemPedido.query.delete()
    # Deletar todos os pedidos
    if Pedido.query.filter(Pedido.pago == False).first():  # Verifica se existe algum pedido não pago
        Pedido.query.delete()
    # Commit das alterações no banco de dados
    from app import db
    db.session.commit()
