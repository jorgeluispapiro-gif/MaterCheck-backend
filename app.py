import random
from datetime import datetime
from flask import Flask
from flask_cors import CORS
from flask_restx import Api, Resource, fields
from database import SessaoBanco
from models import Checklist, Execucao, ItemChecklist, MensagemApoio, RespostaItem, Usuario

app = Flask(__name__)

# CORS permite que o frontend separado, aberto diretamente pelo index.html,
# consiga consumir a API Flask durante o desenvolvimento do MVP.
CORS(app)

# Flask-RESTX foi usado para organizar a API em recursos REST
# e gerar automaticamente a documentação Swagger em /docs.

@app.get('/')
def inicio():
    return {'mensagem': 'API MaterCheck pronta e funcionando!'}, 200

api = Api(app, version='1.0', title='MaterCheck API', description='API para organização da jornada da Maternidade', doc='/docs', prefix='/api')
modelo_usuario = api.model("Usuario", {"nome" : fields.String(required=True, description="Nome do usuário"), 
"email" : fields.String(required=True, description="Email do usuário")})
modelo_checklist = api.model("Checklist", {
    "titulo": fields.String(required=True, description="Título do checklist"),
    "descricao": fields.String(required=False, description="Descrição do checklist"),
    "usuario_id": fields.Integer(required=True, description="ID do usuário criador")
})
modelo_resposta_item = api.model("RespostaItem", {
    "item_id": fields.Integer(required=True, description="ID do item modelo respondido"),
    "status": fields.String(required=True, description="Status da resposta"),
    "comentario": fields.String(required=False, description="Comentário da usuária")
})
modelo_execucao = api.model("Execucao", {
    "usuario_id": fields.Integer(required=True, description="ID do usuário que iniciou o checklist"),
    "checklist_id": fields.Integer(required=True, description="ID do checklist que será executado")
})

@api.route('/usuarios')
class Usuarios(Resource):

    def get(self):
        #para listar usuário
        sessao = SessaoBanco()
        try:
            usuarios = sessao.query(Usuario).all()
            resultado = []
            for usuario in usuarios:
                resultado.append({
                    'id': usuario.id,
                    'nome': usuario.nome,
                    'email': usuario.email
                })
            return resultado, 200
        finally:
            sessao.close()


    @api.expect(modelo_usuario)
    def post(self):
        dados = api.payload
        sessao = SessaoBanco()

        try:
            usuario_existente = sessao.query(Usuario).filter_by(email=dados['email']).first()

            if usuario_existente is not None:
                return {'mensagem': 'E-mail já cadastrado.'}, 400

            novo_usuario = Usuario(
                nome=dados['nome'],
                email=dados['email']
            )

            sessao.add(novo_usuario)
            sessao.commit()
            sessao.refresh(novo_usuario)

            return {
                'id': novo_usuario.id,
                'nome': novo_usuario.nome,
                'email': novo_usuario.email
            }, 201
        finally:
            sessao.close()

@api.route('/usuarios/<int:id>')
class UsuarioPorId(Resource):
    def delete(self, id):
        sessao = SessaoBanco()
        try:
            usuario = sessao.query(Usuario).filter_by(id=id).first()
            if usuario is None:
                return {'mensagem': 'Não encontrado!'}, 404

            sessao.delete(usuario)
            sessao.commit()

            return {'mensagem': 'Usuário excluído!'}, 200
        finally:
            sessao.close()


@api.route('/checklists')
class Checklists(Resource):

    def get(self):
        sessao = SessaoBanco()
        try:
            checklists = sessao.query(Checklist).all()
            resultado = []

            for checklist in checklists:
                resultado.append({
                    'id': checklist.id,
                    'titulo': checklist.titulo,
                    'descricao': checklist.descricao,
                    'origem': checklist.origem,
                    'usuario_id': checklist.usuario_id
                })

            return resultado, 200
        finally:
            sessao.close()

    @api.expect(modelo_checklist)
    def post(self):
        dados = api.payload
        sessao = SessaoBanco()

        try:
            usuario = sessao.query(Usuario).filter_by(id=dados['usuario_id']).first()

            if usuario is None:
                return {'mensagem': 'Usuário não encontrado.'}, 404

            novo_checklist = Checklist(
                titulo=dados['titulo'],
                descricao=dados.get('descricao'),
                origem='usuario',
                usuario_id=dados['usuario_id']
            )

            sessao.add(novo_checklist)
            sessao.commit()
            sessao.refresh(novo_checklist)

            return {
                'id': novo_checklist.id,
                'titulo': novo_checklist.titulo,
                'descricao': novo_checklist.descricao,
                'origem': novo_checklist.origem,
                'usuario_id': novo_checklist.usuario_id
            }, 201
        finally:
            sessao.close()


@api.route('/checklists/<int:id>')
class ChecklistPorId(Resource):

    def delete(self, id):
        sessao = SessaoBanco()

        try:
            checklist = sessao.query(Checklist).filter_by(id=id).first()

            if checklist is None:
                return {'mensagem': 'Checklist não encontrado.'}, 404

            if checklist.origem == 'sistema':
                return {'mensagem': 'Checklists oficiais do MaterCheck não podem ser excluídos.'}, 403

            sessao.delete(checklist)
            sessao.commit()

            return {'mensagem': 'Checklist excluído com sucesso.'}, 200
        finally:
            sessao.close()


@api.route('/checklists/<int:id>/itens')
class ItensDoChecklist(Resource):

    def get(self, id):
        sessao = SessaoBanco()

        try:
            checklist = sessao.query(Checklist).filter_by(id=id).first()

            if checklist is None:
                return {'mensagem': 'Checklist não encontrado.'}, 404

            itens = sessao.query(ItemChecklist).filter_by(checklist_id=id).order_by(ItemChecklist.ordem).all()
            resultado = []

            for item in itens:
                resultado.append({
                    'id': item.id,
                    'checklist_id': item.checklist_id,
                    'texto': item.texto,
                    'ordem': item.ordem,
                    'obrigatorio': item.obrigatorio
                })

            return resultado, 200
        finally:
            sessao.close()


@api.route('/execucoes')
class Execucoes(Resource):

    def get(self):
        sessao = SessaoBanco()

        try:
            execucoes = sessao.query(Execucao).all()
            resultado = []

            for execucao in execucoes:
                resultado.append({
                    'id': execucao.id,
                    'usuario_id': execucao.usuario_id,
                    'checklist_id': execucao.checklist_id,
                    'data_inicio': execucao.data_inicio.isoformat(),
                    'data_ultima_atualizacao': execucao.data_ultima_atualizacao.isoformat()
                })

            return resultado, 200
        finally:
            sessao.close()

    @api.expect(modelo_execucao)
    def post(self):
        dados = api.payload
        sessao = SessaoBanco()

        try:
            usuario = sessao.query(Usuario).filter_by(id=dados['usuario_id']).first()

            if usuario is None:
                return {'mensagem': 'Usuário não encontrado.'}, 404

            checklist = sessao.query(Checklist).filter_by(id=dados['checklist_id']).first()

            if checklist is None:
                return {'mensagem': 'Checklist não encontrado.'}, 404

            agora = datetime.now()
            nova_execucao = Execucao(
                usuario_id=dados['usuario_id'],
                checklist_id=dados['checklist_id'],
                data_inicio=agora,
                data_ultima_atualizacao=agora
            )

            sessao.add(nova_execucao)
            sessao.commit()
            sessao.refresh(nova_execucao)

            return {
                'mensagem': 'Execução iniciada com sucesso.',
                'id': nova_execucao.id,
                'usuario_id': nova_execucao.usuario_id,
                'checklist_id': nova_execucao.checklist_id,
                'data_inicio': nova_execucao.data_inicio.isoformat(),
                'data_ultima_atualizacao': nova_execucao.data_ultima_atualizacao.isoformat()
            }, 201
        finally:
            sessao.close()


@api.route('/execucoes/<int:id>')
class ExecucaoPorId(Resource):

    def delete(self, id):
        sessao = SessaoBanco()

        try:
            execucao = sessao.query(Execucao).filter_by(id=id).first()

            if execucao is None:
                return {'mensagem': 'Execução não encontrada.'}, 404

            sessao.delete(execucao)
            sessao.commit()

            return {'mensagem': 'Execução excluída com sucesso.'}, 200
        finally:
            sessao.close()


@api.route('/execucoes/<int:id>/respostas')
class RespostasDaExecucao(Resource):

    def get(self, id):
        sessao = SessaoBanco()

        try:
            execucao = sessao.query(Execucao).filter_by(id=id).first()

            if execucao is None:
                return {'mensagem': 'Execução não encontrada.'}, 404

            respostas = sessao.query(RespostaItem).filter_by(execucao_id=id).all()
            resultado = []

            for resposta in respostas:
                resultado.append({
                    'id': resposta.id,
                    'execucao_id': resposta.execucao_id,
                    'item_id': resposta.item_id,
                    'status': resposta.status,
                    'comentario': resposta.comentario,
                    'data_resposta': resposta.data_resposta.isoformat()
                })

            return resultado, 200
        finally:
            sessao.close()

    @api.expect(modelo_resposta_item)
    def post(self, id):
        status_permitidos = ['pendente', 'concluido', 'nao_conforme', 'nao_aplica']
        dados = api.payload
        sessao = SessaoBanco()

        try:
            execucao = sessao.query(Execucao).filter_by(id=id).first()

            if execucao is None:
                return {'mensagem': 'Execução não encontrada.'}, 404

            item = sessao.query(ItemChecklist).filter_by(id=dados['item_id']).first()

            if item is None:
                return {'mensagem': 'Item do checklist não encontrado.'}, 404

            if item.checklist_id != execucao.checklist_id:
                return {
                    'mensagem': 'O item informado não pertence ao checklist desta execução.'
                }, 400

            if dados['status'] not in status_permitidos:
                return {
                    'mensagem': 'Status inválido.',
                    'status_permitidos': status_permitidos
                }, 400

            resposta = sessao.query(RespostaItem).filter_by(
                execucao_id=id,
                item_id=dados['item_id']
            ).first()

            agora = datetime.now()

            if resposta is None:
                resposta = RespostaItem(
                    execucao_id=id,
                    item_id=dados['item_id'],
                    status=dados['status'],
                    comentario=dados.get('comentario'),
                    data_resposta=agora
                )
                sessao.add(resposta)
                status_http = 201
            else:
                resposta.status = dados['status']
                resposta.comentario = dados.get('comentario')
                resposta.data_resposta = agora
                status_http = 200

            execucao.data_ultima_atualizacao = agora
            sessao.commit()

            return {
                'mensagem': 'Resposta registrada com sucesso.',
                'execucao_id': resposta.execucao_id,
                'item_id': resposta.item_id,
                'status': resposta.status
            }, status_http
        finally:
            sessao.close()


@api.route('/execucoes/<int:id>/metricas')
class MetricasDaExecucao(Resource):

    def get(self, id):
        sessao = SessaoBanco()

        try:
            execucao = sessao.query(Execucao).filter_by(id=id).first()

            if execucao is None:
                return {'mensagem': 'Execução não encontrada.'}, 404

            total_itens = sessao.query(ItemChecklist).filter_by(
                checklist_id=execucao.checklist_id
            ).count()

            respostas = sessao.query(RespostaItem).filter_by(execucao_id=id).all()
            concluidos = 0
            pendente_registrado = 0
            nao_conformes = 0
            nao_aplica = 0

            for resposta in respostas:
                if resposta.status == 'concluido':
                    concluidos += 1
                elif resposta.status == 'pendente':
                    pendente_registrado += 1
                elif resposta.status == 'nao_conforme':
                    nao_conformes += 1
                elif resposta.status == 'nao_aplica':
                    nao_aplica += 1

            itens_respondidos = len(respostas)
            sem_resposta = total_itens - itens_respondidos
            pendentes = pendente_registrado + sem_resposta

            if total_itens == 0:
                percentual_concluido = 0
            else:
                percentual_concluido = round((concluidos / total_itens) * 100, 2)

            return {
                'execucao_id': execucao.id,
                'checklist_id': execucao.checklist_id,
                'total_itens': total_itens,
                'itens_respondidos': itens_respondidos,
                'concluidos': concluidos,
                'pendentes': pendentes,
                'pendente_registrado': pendente_registrado,
                'sem_resposta': sem_resposta,
                'nao_conformes': nao_conformes,
                'nao_aplica': nao_aplica,
                'percentual_concluido': percentual_concluido
            }, 200
        finally:
            sessao.close()


@api.route('/mensagens/apoio')
class MensagensApoio(Resource):

    def get(self):
        sessao = SessaoBanco()

        try:
            mensagens = sessao.query(MensagemApoio).filter_by(ativo=1).all()

            if not mensagens:
                return {'mensagem': 'Nenhuma mensagem de apoio ativa encontrada.'}, 404

            mensagem_escolhida = random.choice(mensagens)

            return {
                'id': mensagem_escolhida.id,
                'contexto': mensagem_escolhida.contexto,
                'texto': mensagem_escolhida.texto
            }, 200
        finally:
            sessao.close()

if __name__ == '__main__':
    app.run(debug=True)
    # O modo debug foi ativado apenas para desenvolvimento local por ser um MVP. Em produção, o modo debug deve ser desativado para segurança e desempenho conforme pesquisei
