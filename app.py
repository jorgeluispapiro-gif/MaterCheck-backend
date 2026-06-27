from flask import Flask
from flask_restx import Api, Resource, fields
from database import SessaoBanco
from models import Checklist, ItemChecklist, Usuario

app = Flask(__name__)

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

if __name__ == '__main__':
    app.run(debug=True)
    # O modo debug foi ativado apenas para desenvolvimento local por ser um MVP. Em produção, o modo debug deve ser desativado para segurança e desempenho conforme pesquisei
