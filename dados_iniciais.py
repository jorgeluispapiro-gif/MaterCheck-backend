from database import Base, SessaoBanco, motor
from models import Checklist, ItemChecklist, MensagemApoio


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


mensagens_apoio = [
    "Um passo de cada vez. Você não precisa resolver tudo agora.",
    "Organizar as informações também é uma forma de cuidado.",
    "Cuidar da mãe também faz parte do cuidado com o bebê.",
    "Você pode registrar dúvidas e conversar com sua equipe de saúde.",
    "Nem tudo precisa estar perfeito. O importante é acompanhar com calma.",
    "Anotar pendências ajuda a pedir apoio com mais clareza.",
    "Respire. Revise o checklist no seu tempo.",
    "Você não precisa guardar tudo de cabeça. Use este espaço para se organizar.",
    "Pequenos registros podem ajudar nas próximas consultas.",
    "Pedir ajuda também é cuidado.",
    "Quando algo gerar dúvida, registre e leve para um profissional de saúde.",
    "Cada etapa pode ser acompanhada com calma, informação e apoio.",
    "Alguns pontos ainda precisam de atenção. Anote suas dúvidas e busque orientação.",
    "Seu cuidado também importa.",
    "Organização não é cobrança. É apoio para atravessar uma fase cheia de mudanças.",
    "Registrar informações importantes pode tornar a conversa com a equipe de saúde mais clara.",
    "Você pode voltar a este checklist sempre que precisar reorganizar as ideias.",
    "Hoje, foque apenas no próximo passo possível.",
    "Cuidar da rotina também é uma forma de acolher a si mesma.",
    "Dúvidas fazem parte do caminho. Anotá-las ajuda a não carregar tudo sozinha.",
    "Escreva como você se sente. Registrar também pode ser uma forma de aliviar a mente.",
    "Conversar com alguém de confiança pode ajudar a organizar o que você está sentindo.",
    "Você não precisa estar feliz o tempo todo. Sentir cansaço, medo ou dúvida também faz parte de momentos de mudança.",
    "Nem todas as jornadas são iguais. A sua história tem seu próprio tempo, seus desafios e suas necessidades.",
    "Uma etapa de cada vez. Você não precisa carregar hoje todo o peso do futuro.",
    "Se puder, fale com uma amiga ou alguém da sua rede de apoio.",
    "Não precisa ser perfeito. Precisa ser possível, humano e cuidadoso com você.",
    "Nem tudo está sob seu controle. Faça o que estiver ao seu alcance hoje, com calma.",
    "Quando os pensamentos ficarem pesados, anote o que está sentindo e procure apoio.",
    "Você pode pedir ajuda sem precisar justificar tudo.",
    "Cuidar de você não é egoísmo. Também faz parte do cuidado com essa fase.",
    "Alguns dias serão mais difíceis que outros. Use este espaço para se organizar sem se cobrar demais.",
    "Cuidar envolve esforço, mas você não precisa carregar tudo sozinha.",
    "Anotar dúvidas pode ajudar na conversa com a equipe de saúde.",
    "Pequenos registros podem facilitar o acompanhamento das próximas consultas.",
    "Organizar documentos e dúvidas ajuda a tornar o pré-natal mais claro.",
    "Cada consulta pode ser uma oportunidade para perguntar, registrar e se orientar melhor.",
    "Revise o checklist com calma e registre o que ainda precisa confirmar.",
    "Preparar documentos, contatos e itens importantes pode trazer mais clareza para o momento do parto.",
    "Você não precisa resolver tudo de uma vez. Avance item por item.",
    "O pós-parto também exige cuidado com a mãe. Suas necessidades importam.",
    "Use este espaço para anotar orientações, dúvidas e pontos que precisam de atenção.",
    "Pendências não significam fracasso. Elas mostram o que ainda precisa ser organizado.",
    "Se algo ficou em aberto, registre e retome quando for possível.",
    "Cada etapa registrada ajuda a enxergar melhor o que já foi organizado.",
    "Você avançou em alguns pontos. Continue no seu ritmo.",
    "Acompanhar o progresso ajuda a reduzir a sensação de carregar tudo de cabeça."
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


def popular_mensagens_apoio():
    sessao = SessaoBanco()

    try:
        for texto in mensagens_apoio:
            mensagem_existente = sessao.query(MensagemApoio).filter_by(texto=texto).first()

            if mensagem_existente is None:
                nova_mensagem = MensagemApoio(
                    contexto="geral",
                    texto=texto,
                    ativo=1
                )
                sessao.add(nova_mensagem)

        sessao.commit()

        total_mensagens = sessao.query(MensagemApoio).filter_by(ativo=1).count()
        print(f"Mensagens de apoio criadas/atualizadas: {total_mensagens}.")
    finally:
        sessao.close()


if __name__ == "__main__":
    Base.metadata.create_all(bind=motor)
    popular_checklist_primeiros_passos()
    popular_mensagens_apoio()
