from flask import Blueprint, request, render_template, redirect, url_for, flash
from src.emprestimos_app.models import db, Usuario

usuarios_bp = Blueprint('usuarios', __name__)

@usuarios_bp.route('/usuarios', methods=['GET'])
def listar_usuarios():
    usuarios = Usuario.query.all()
    return render_template('usuarios/usuarios.html', lista_usuarios=usuarios)

@usuarios_bp.route('/usuarios/adicionar', methods=['POST'])
def adicionar_usuario():
    # Pega os dados digitados no formulário (pelos atributos 'name' do HTML)
    nome = request.form.get('nome')
    email = request.form.get('email')

    # Validação básica
    if not nome or not email:
        flash('Nome e e-mail são obrigatórios!', 'erro')
        return redirect(url_for('usuarios.listar_usuarios'))

    # Verifica se o e-mail já existe no banco
    if Usuario.query.filter_by(email=email).first():
        flash('Este e-mail já está cadastrado!', 'erro')
        return redirect(url_for('usuarios.listar_usuarios'))

    # Salva o novo usuário no banco de dados
    novo_usuario = Usuario(nome=nome, email=email)
    db.session.add(novo_usuario)
    db.session.commit()

    flash('Usuário cadastrado com sucesso!', 'sucesso')
    return redirect(url_for('usuarios.listar_usuarios'))

@usuarios_bp.route('/usuarios/deletar/<int:id>', methods=['POST'])
def deletar_usuario(id):
    usuario = Usuario.query.get(id)
    
    if not usuario:
        flash('Usuário não encontrado!', 'erro')
        return redirect(url_for('usuarios.listar_usuarios'))

    # Validação de segurança: Impede de deletar um usuário que já pegou itens emprestados
    if usuario.emprestimos:
        flash('Não é possível remover este usuário, pois ele possui histórico de empréstimos!', 'erro')
        return redirect(url_for('usuarios.listar_usuarios'))

    # Remove do banco
    db.session.delete(usuario)
    db.session.commit()

    flash('Usuário removido com sucesso!', 'sucesso')
    return redirect(url_for('usuarios.listar_usuarios'))