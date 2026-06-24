from flask import Flask
from flask_restx import Api, Resource

app = Flask(__name__)

# Flask-RESTX foi usado para organizar a API em recursos REST
# e gerar automaticamente a documentação Swagger em /docs.

@app.get('/')
def inicio():
    return {'mensagem': 'API MaterCheck pronta e funcionando!'}, 200

api = Api(app, version='1.0', title='MaterCheck API', description='API para organização da jornada da Maternidade', doc='/docs', prefix='/api')

if __name__ == '__main__':
    app.run(debug=True)
    # O modo debug foi ativado apenas para desenvolvimento local por ser um MVP. Em produção, o modo debug deve ser desativado para segurança e desempenho conforme pesquisei
