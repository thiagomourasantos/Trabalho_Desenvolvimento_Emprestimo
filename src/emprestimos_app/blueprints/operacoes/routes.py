from flask import Blueprint, request, render_template, redirect, url_for, flash
from src.emprestimos_app.models import db, Emprestimo, Usuario, Item
from datetime import datetime

operacoes_bp = Blueprint('operacoes', __name__)

# Rota para abrir a tela de Empréstimos e Devoluções
@operacoes_bp.route('/emprestimos', methods=['GET'])
def painel_emprestimos():
    usuarios = Usuario.query.all()
    
    # Mostra no seletor apenas itens que NÃO estão emprestados
    itens_disponiveis = Item.query.filter_by(disponivel=True).all()
    
    # Busca quem está com itens no momento (data_devolucao em branco)
    emprestimos_ativos = Emprestimo.query.filter_by(data_devolucao=None).all()

    # MUDANÇA AQUI: Apontando para a subpasta 'operacoes'
    return render_template('operacoes/emprestimo_devolucao.html',
                           usuarios=usuarios,
                           itens_disponiveis=itens_disponiveis,
                           emprestimos_ativos=emprestimos_ativos)

# Rota para registrar o Empréstimo
@operacoes_bp.route('/emprestimos/novo', methods=['POST'])
def novo_emprestimo():
    usuario_id = request.form.get('usuario_id')
    item_id = request.form.get('item_id')

    item = Item.query.get(item_id)

    # REGRA DE NEGÓCIO 1: Um item não pode ser emprestado se já estiver em uso [cite: 31]
    if not item or not item.disponivel:
        flash('Este item não está disponível para empréstimo!', 'erro')
        return redirect(url_for('operacoes.painel_emprestimos'))

    # Cria o registro do empréstimo
    novo_emprestimo = Emprestimo(usuario_id=usuario_id, item_id=item_id)
    
    # Muda o status do item para "Em uso"
    item.disponivel = False

    db.session.add(novo_emprestimo)
    db.session.commit()

    flash('Empréstimo realizado com sucesso!', 'sucesso')
    return redirect(url_for('operacoes.painel_emprestimos'))

# Rota para registrar a Devolução
@operacoes_bp.route('/emprestimos/devolver/<int:id>', methods=['POST'])
def registrar_devolucao(id):
    emprestimo = Emprestimo.query.get(id)

    if not emprestimo or emprestimo.data_devolucao:
        flash('Empréstimo não encontrado ou já devolvido!', 'erro')
        return redirect(url_for('operacoes.painel_emprestimos'))

    # REGRA DE NEGÓCIO 2: Devolução garantindo a responsabilidade do item [cite: 32]
    # Marca a data e hora exata da devolução
    emprestimo.data_devolucao = datetime.utcnow()
    
    # Devolve o item para a prateleira (fica disponível de novo)
    emprestimo.item.disponivel = True

    db.session.commit()

    flash('Devolução registrada com sucesso!', 'sucesso')
    return redirect(url_for('operacoes.painel_emprestimos'))