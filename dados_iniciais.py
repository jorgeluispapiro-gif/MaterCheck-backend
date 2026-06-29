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


checklists_oficiais = [
    {
        "titulo": "Consulta de pré-natal: antes, durante e depois",
        "descricao": (
            "Caminho: Pré-natal. Pergunta-guia: Como me preparar e registrar cada consulta de pré-natal? "
            "Periodicidade recomendada: a cada consulta."
        ),
        "itens": [
            "Confirmar data e horário da próxima consulta de pré-natal",
            "Confirmar local da consulta",
            "Separar documento de identificação",
            "Separar CPF",
            "Separar cartão do SUS ou dados do plano de saúde",
            "Separar Caderneta da Gestante",
            "Separar exames anteriores",
            "Separar receitas ou orientações anteriores",
            "Anotar principais dúvidas antes da consulta",
            "Anotar sintomas ou desconfortos desde a última consulta",
            "Anotar mudanças importantes percebidas desde a última consulta",
            "Anotar medicamentos, vitaminas ou suplementos em uso",
            "Anotar se houve atendimento de urgência desde a última consulta",
            "Anotar se houve sangramento, dor intensa, febre ou outro sinal que preocupou",
            "Anotar questões sobre alimentação para perguntar ao profissional",
            "Anotar questões sobre sono, cansaço ou rotina",
            "Anotar questões sobre trabalho, esforço físico ou deslocamento",
            "Anotar dúvidas sobre atividade física, se houver",
            "Anotar dúvidas sobre saúde emocional",
            "Perguntar sobre exames solicitados",
            "Registrar exames solicitados na consulta",
            "Registrar orientações recebidas",
            "Registrar medicamentos, vitaminas ou suplementos orientados pelo profissional",
            "Registrar encaminhamentos para outros profissionais ou serviços",
            "Registrar data prevista de retorno",
            "Registrar documentos ou resultados que precisam ser levados na próxima consulta",
            "Registrar se a Caderneta da Gestante foi atualizada",
            "Registrar observações livres sobre a consulta"
        ]
    },
    {
        "titulo": "Exames, vacinas e documentos do pré-natal",
        "descricao": (
            "Caminho: Pré-natal. Pergunta-guia: Como acompanhar exames, vacinas e documentos da gestação? "
            "Checklist organizacional sobre o que foi solicitado ou orientado pela equipe de saúde."
        ),
        "itens": [
            "Registrar quais exames foram solicitados pelo profissional de saúde",
            "Registrar a data em que os exames foram solicitados",
            "Registrar onde os exames serão realizados",
            "Registrar se há necessidade de agendamento",
            "Registrar se há preparo necessário informado pelo serviço de saúde",
            "Registrar a data marcada para realização dos exames",
            "Marcar exames como realizados após a coleta ou procedimento",
            "Registrar se os resultados já foram recebidos",
            "Separar resultados para levar à próxima consulta",
            "Anotar dúvidas sobre resultados para conversar com a equipe de saúde",
            "Registrar exames que ainda estão pendentes",
            "Registrar motivo da pendência, se houver",
            "Registrar se houve dificuldade para agendar ou realizar algum exame",
            "Registrar se foi solicitada nova coleta ou repetição de exame",
            "Registrar se recebeu orientação sobre atualização vacinal",
            "Conferir cartão de vacinas com a equipe de saúde",
            "Registrar vacinas orientadas pelo serviço de saúde",
            "Registrar data prevista para vacinação, se informada",
            "Registrar vacina já realizada, se houver orientação profissional",
            "Registrar reações ou dúvidas para conversar com a equipe de saúde",
            "Conferir se a Caderneta da Gestante está preenchida",
            "Conferir se consultas foram registradas na Caderneta",
            "Conferir se exames foram registrados na Caderneta",
            "Conferir se vacinas foram registradas na Caderneta",
            "Criar ou atualizar pasta física/digital da gestação",
            "Salvar foto ou cópia digital dos principais documentos, se desejar",
            "Registrar documentos que precisam ser levados em próximas consultas",
            "Registrar observações livres sobre exames, vacinas e documentos"
        ]
    },
    {
        "titulo": "Preparação para o parto e mala da maternidade",
        "descricao": (
            "Caminho: Preparação para o parto. Pergunta-guia: Como me preparar para o dia do parto? "
            "Periodicidade recomendada: revisar a partir do sexto mês e semanalmente no final da gestação."
        ),
        "itens": [
            "Confirmar maternidade ou serviço de referência",
            "Salvar telefone da maternidade ou serviço de referência",
            "Salvar endereço da maternidade",
            "Verificar rota principal até a maternidade",
            "Verificar rota alternativa até a maternidade",
            "Planejar meio de transporte",
            "Definir quem será acompanhante",
            "Salvar telefone do acompanhante",
            "Salvar contato de familiares ou rede de apoio",
            "Separar documento de identificação da mãe",
            "Separar CPF",
            "Separar cartão do SUS ou plano de saúde",
            "Separar Caderneta da Gestante",
            "Separar exames recentes",
            "Separar orientações médicas ou documentos solicitados",
            "Separar roupas confortáveis para a mãe",
            "Separar roupa para saída da maternidade",
            "Separar chinelo ou calçado confortável",
            "Separar itens de higiene pessoal da mãe",
            "Separar absorventes ou itens de pós-parto conforme orientação recebida",
            "Separar carregador de celular",
            "Separar lista de contatos importantes",
            "Separar roupas do bebê em trocas organizadas",
            "Separar meias do bebê",
            "Separar touca do bebê",
            "Separar manta ou cobertor do bebê",
            "Separar fraldas",
            "Separar itens básicos de higiene do bebê",
            "Separar roupa de saída do bebê",
            "Identificar sacolas ou separar por conjuntos de uso",
            "Conferir se as roupas do bebê estão lavadas e organizadas",
            "Registrar pendências de compra",
            "Registrar pendências de lavagem ou organização",
            "Registrar dúvidas sobre quando procurar a maternidade",
            "Registrar orientações recebidas sobre sinais de trabalho de parto",
            "Registrar observações livres sobre a preparação para o parto"
        ]
    },
    {
        "titulo": "Pós-parto no hospital e alta",
        "descricao": (
            "Caminho: Pós-parto e primeiros cuidados. Pergunta-guia: O bebê nasceu, "
            "o que preciso acompanhar antes da alta?"
        ),
        "itens": [
            "Registrar data e horário do nascimento",
            "Registrar nome da maternidade ou hospital",
            "Registrar nome do profissional ou equipe de referência, se informado",
            "Registrar orientações recebidas sobre recuperação da mãe",
            "Registrar orientações recebidas sobre cuidados com o bebê",
            "Anotar dúvidas para médico, enfermagem ou equipe de apoio",
            "Anotar intercorrências observadas com a mãe",
            "Anotar intercorrências observadas com o bebê",
            "Registrar orientações sobre amamentação",
            "Registrar dificuldades ou dúvidas sobre amamentação",
            "Registrar se recebeu orientação sobre pega, posição ou frequência das mamadas",
            "Registrar se recebeu orientação sobre sinais de alerta para a mãe",
            "Registrar se recebeu orientação sobre sinais de alerta para o bebê",
            "Registrar se recebeu orientação sobre retorno da mãe",
            "Registrar se recebeu orientação sobre primeira consulta do bebê",
            "Registrar contatos de emergência ou serviço de referência",
            "Verificar documentos entregues pela maternidade",
            "Verificar orientações sobre certidão de nascimento",
            "Verificar orientações sobre declaração de nascido vivo",
            "Registrar se recebeu orientação sobre Teste do Pezinho",
            "Registrar data prevista para realização do Teste do Pezinho",
            "Registrar se recebeu orientação sobre Teste do Olhinho",
            "Registrar se recebeu orientação sobre Teste da Orelhinha",
            "Registrar se recebeu orientação sobre Teste do Coraçãozinho",
            "Registrar dúvidas sobre testes neonatais",
            "Organizar documentos do bebê",
            "Organizar documentos da mãe para alta",
            "Registrar informações sobre alta hospitalar",
            "Registrar medicamentos ou cuidados orientados para a mãe",
            "Registrar cuidados orientados para o bebê",
            "Registrar data ou orientação de retorno ao serviço de saúde",
            "Registrar observações livres sobre internação e alta"
        ]
    },
    {
        "titulo": "Primeiros dias em casa com o bebê",
        "descricao": (
            "Caminho: Pós-parto e primeiros cuidados. Pergunta-guia: Voltei para casa, "
            "o que preciso observar e organizar?"
        ),
        "itens": [
            "Registrar como foi a primeira noite em casa",
            "Registrar principais dúvidas do dia",
            "Registrar orientações recebidas na alta",
            "Separar documentos para a primeira consulta do bebê",
            "Separar documentos para retorno da mãe",
            "Registrar data da primeira consulta do bebê",
            "Registrar data do retorno da mãe",
            "Registrar dúvidas sobre amamentação",
            "Registrar dificuldades com amamentação, se houver",
            "Registrar dúvidas sobre sono e rotina",
            "Registrar dúvidas sobre banho e higiene",
            "Registrar dúvidas sobre troca de fraldas",
            "Registrar dúvidas sobre cuidados com umbigo, se houver orientação recebida",
            "Registrar observações sobre alimentação do bebê",
            "Registrar observações sobre sono do bebê",
            "Registrar observações sobre choro ou desconforto",
            "Registrar sinais ou situações que precisam ser relatadas ao profissional",
            "Registrar como a mãe está se sentindo fisicamente",
            "Registrar como a mãe está se sentindo emocionalmente",
            "Registrar necessidade de ajuda em casa",
            "Definir pessoa de apoio para tarefas domésticas",
            "Definir pessoa de apoio para deslocamentos ou consultas",
            "Registrar contatos úteis",
            "Registrar pendências de documentos",
            "Registrar pendências de consulta",
            "Registrar pendências de exames ou testes",
            "Registrar dúvidas para a próxima consulta",
            "Registrar observações livres dos primeiros dias em casa"
        ]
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


def popular_demais_checklists_oficiais():
    sessao = SessaoBanco()

    try:
        for dados_checklist in checklists_oficiais:
            checklist = sessao.query(Checklist).filter_by(
                titulo=dados_checklist["titulo"],
                origem="sistema"
            ).first()

            if checklist is None:
                checklist = Checklist(
                    titulo=dados_checklist["titulo"],
                    descricao=dados_checklist["descricao"],
                    origem="sistema",
                    usuario_id=None
                )
                sessao.add(checklist)
                sessao.commit()
                sessao.refresh(checklist)

            for ordem, texto in enumerate(dados_checklist["itens"], start=1):
                item_existente = sessao.query(ItemChecklist).filter_by(
                    checklist_id=checklist.id,
                    ordem=ordem
                ).first()

                if item_existente is None:
                    novo_item = ItemChecklist(
                        checklist_id=checklist.id,
                        texto=texto,
                        ordem=ordem,
                        obrigatorio=1
                    )
                    sessao.add(novo_item)

            sessao.commit()

        total_checklists = sessao.query(Checklist).filter_by(origem="sistema").count()
        print(f"Checklists oficiais criados/atualizados: {total_checklists}.")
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
    popular_demais_checklists_oficiais()
    popular_mensagens_apoio()
