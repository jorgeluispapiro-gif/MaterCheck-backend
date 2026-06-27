from database import Base, SessaoBanco, motor
from models import Checklist, ItemChecklist


itens_primeiros_passos = [
    {
        "texto": "Confirmar a gravidez em serviço de saúde ou com profissional habilitado",
        "ordem": 1,
        "obrigatorio": 1
    },
    {
        "texto": "Agendar a primeira consulta de pré-natal",
        "ordem": 2,
        "obrigatorio": 1
    },
    {
        "texto": "Anotar a data da última menstruação ou a estimativa de idade gestacional",
        "ordem": 3,
        "obrigatorio": 1
    },
    {
        "texto": "Separar documentos pessoais",
        "ordem": 4,
        "obrigatorio": 1
    },
    {
        "texto": "Separar cartão do SUS, carteira do plano ou dados do serviço de saúde",
        "ordem": 5,
        "obrigatorio": 1
    },
    {
        "texto": "Reunir exames, laudos ou receitas recentes",
        "ordem": 6,
        "obrigatorio": 1
    },
    {
        "texto": "Informar histórico de saúde relevante ao profissional",
        "ordem": 7,
        "obrigatorio": 1
    },
    {
        "texto": "Listar medicamentos, vitaminas ou suplementos em uso",
        "ordem": 8,
        "obrigatorio": 1
    },
    {
        "texto": "Perguntar ao profissional sobre suplementação indicada para a gestação",
        "ordem": 9,
        "obrigatorio": 1
    },
    {
        "texto": "Atualizar ou verificar o cartão de vacinas",
        "ordem": 10,
        "obrigatorio": 1
    },
    {
        "texto": "Registrar dúvidas para a primeira consulta",
        "ordem": 11,
        "obrigatorio": 0
    },
    {
        "texto": "Registrar sintomas, desconfortos ou sinais que preocupam",
        "ordem": 12,
        "obrigatorio": 1
    },
    {
        "texto": "Organizar contatos importantes",
        "ordem": 13,
        "obrigatorio": 0
    },
    {
        "texto": "Identificar a unidade de saúde, maternidade de referência ou serviço de acompanhamento",
        "ordem": 14,
        "obrigatorio": 1
    },
    {
        "texto": "Verificar direitos e orientações iniciais sobre trabalho, consultas e documentação",
        "ordem": 15,
        "obrigatorio": 0
    },
    {
        "texto": "Criar uma pasta física ou digital para documentos da gestação",
        "ordem": 16,
        "obrigatorio": 0
    },
    {
        "texto": "Combinar uma rede inicial de apoio",
        "ordem": 17,
        "obrigatorio": 0
    },
    {
        "texto": "Registrar observações livres sobre este início da gestação",
        "ordem": 18,
        "obrigatorio": 0
    }
]


def popular_checklist_primeiros_passos():
    sessao = SessaoBanco()

    try:
        checklist = sessao.query(Checklist).filter_by(
            titulo="Primeiros passos após descobrir a gravidez",
            origem="sistema"
        ).first()

        if checklist is None:
            checklist = Checklist(
                titulo="Primeiros passos após descobrir a gravidez",
                descricao=(
                    "Caminho: Pré-natal. Pergunta-guia: Estou grávida, o que fazer agora? "
                    "Checklist organizacional; não substitui consulta, diagnóstico ou orientação profissional."
                ),
                origem="sistema",
                usuario_id=None
            )
            sessao.add(checklist)
            sessao.commit()
            sessao.refresh(checklist)

        for dados_item in itens_primeiros_passos:
            item_existente = sessao.query(ItemChecklist).filter_by(
                checklist_id=checklist.id,
                ordem=dados_item["ordem"]
            ).first()

            if item_existente is None:
                novo_item = ItemChecklist(
                    checklist_id=checklist.id,
                    texto=dados_item["texto"],
                    ordem=dados_item["ordem"],
                    obrigatorio=dados_item["obrigatorio"]
                )
                sessao.add(novo_item)

        sessao.commit()

        total_itens = sessao.query(ItemChecklist).filter_by(checklist_id=checklist.id).count()
        print(f"Checklist oficial criado/atualizado com {total_itens} itens.")
    finally:
        sessao.close()


if __name__ == "__main__":
    Base.metadata.create_all(bind=motor)
    popular_checklist_primeiros_passos()
