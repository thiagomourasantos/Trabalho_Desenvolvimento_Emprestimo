from flask import Flask, render_template 
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from dotenv import load_dotenv
import os

load_dotenv()

from src.emprestimos_app.models import db

migrate = Migrate()

def create_app():
    app = Flask(__name__)
    
    app.secret_key = 'chave_secreta_super_segura'
    
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    migrate.init_app(app, db)

    from src.emprestimos_app import models

   
    @app.route('/')
    def home():
        return render_template('home.html')
    

    from src.emprestimos_app.blueprints.usuarios.routes import usuarios_bp
    from src.emprestimos_app.blueprints.itens.routes import itens_bp
    from src.emprestimos_app.blueprints.operacoes.routes import operacoes_bp
    
    app.register_blueprint(usuarios_bp)
    app.register_blueprint(itens_bp)
    app.register_blueprint(operacoes_bp)
    
    return app