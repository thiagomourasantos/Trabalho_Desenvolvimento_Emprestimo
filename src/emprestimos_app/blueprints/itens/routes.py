from flask import Blueprint, request, render_template, redirect, url_for, flash
from src.emprestimos_app.models import db, Item, Categoria

itens_bp = Blueprint('itens', __name__)

@itens_bp.route('/itens', methods=['GET'])
def listar_itens():
    # Busca todos os itens cadastrados no banco
    itens = Item.query.all()
    # Busca as categorias para colocar no formulário de cadastro
    categorias = Categoria.query.all()
    
    # MUDANÇA AQUI: Apontando para a subpasta 'itens'
    return render_template('itens/itens.html', lista_itens=itens, categorias=categorias)

@itens_bp.route('/itens/adicionar', methods=['POST'])
def adicionar_item():
    nome = request.form.get('nome')
    categoria_id = request.form.get('categoria_id')

    if not nome or not categoria_id:
        flash('Nome e Categoria são obrigatórios!', 'erro')
        return redirect(url_for('itens.listar_itens'))

    # Cria o item já como 'disponível' por padrão
    novo_item = Item(nome=nome, categoria_id=categoria_id, disponivel=True)
    db.session.add(novo_item)
    db.session.commit()

    flash('Item cadastrado com sucesso!', 'sucesso')
    return redirect(url_for('itens.listar_itens'))