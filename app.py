from flask import Flask
from flask_restx import Api, Resource, fields
from database import SessaoBanco
from models import Usuario

app = Flask(__name__)

# Flask-RESTX foi usado para organizar a API em recursos REST
# e gerar automaticamente a documentação Swagger em /docs.

@app.get('/')
def inicio():
    return {'mensagem': 'API MaterCheck pronta e funcionando!'}, 200

api = Api(app, version='1.0', title='MaterCheck API', description='API para organização da jornada da Maternidade', doc='/docs', prefix='/api')
modelo_usuario = api.model("Usuario", {"nome" : fields.String(required=True, description="Nome do usuário"), 
"email" : fields.String(required=True, description="Email do usuário")})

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

if __name__ == '__main__':
    app.run(debug=True)
    # O modo debug foi ativado apenas para desenvolvimento local por ser um MVP. Em produção, o modo debug deve ser desativado para segurança e desempenho conforme pesquisei
