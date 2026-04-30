from app.extensions import db
from app.models.pagamentos import Pagamento
from app.models.praticante import Praticante
from app.models.planos import Plano
from sqlalchemy import func
from datetime import datetime


def relatorio_geral():

    hoje = datetime.now()

    faturamento_mes = db.session.query(
        func.sum(Pagamento.valor)
    ).filter(
        Pagamento.pago == True
    ).filter(
        func.extract('month', Pagamento.data_pagamento) == hoje.month
    ).filter(
        func.extract('year', Pagamento.data_pagamento) == hoje.year
    ).scalar() or 0


    planos_query = db.session.query(
        Plano.nome,
        func.count(Praticante.id).label("total")
    ).join(
        Praticante, Praticante.plano_id == Plano.id
    ).group_by(
        Plano.nome
    ).order_by(
        func.count(Praticante.id).desc()
    ).all()


    return {
        "faturamento_mes": float(faturamento_mes),
        "planos": [
            {
                "nome": p.nome,
                "quantidade": p.total
            }
            for p in planos_query
        ]
    }
