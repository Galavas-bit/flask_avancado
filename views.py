from flask import render_template, request, redirect, session, flash, url_for
from app import app, db
from models import Pokemon, Usuarios

@app.route('/')
def index():
    lista = Pokemon.query.order_by(Pokemon.id)
    return render_template('lista.html', titulo = 'Pokedex', poken = lista)


@app.route('/new')
def novo():
    if 'usuario_logado' not in session or session['usuario_logado'] == None:
        return redirect(url_for('login', proxima=url_for('novo')))
    return render_template('form.html', titulo = 'Adicione um novo Pokemon')


@app.route('/criar', methods=['POST',])
def criar():
    nome = request.form['nome']
    tipo1 = request.form['tipo1']
    tipo2 = request.form['tipo2']
    pokemon = Pokemon.query.filter_by(nome = nome).first()

    if pokemon:
        flash('Pokemon já existe!')
        return redirect(url_for('index'))
    
    novo_pokemon = Pokemon(nome = nome, tipo1 = tipo1, tipo2 = tipo2)
    db.session.add(novo_pokemon)
    db.session.commit()

    arquivo = request.files['arquivo']
    arquivo.save(f'uploads/{novo_pokemon.filename}')

    return redirect(url_for('index'))


@app.route('/editar/<int:id>')
def editar(id):
    if 'usuario_logado' not in session or session['usuario_logado'] == None:
        return redirect(url_for('login', proxima = url_for('editar' , id=id)))
    poki = Pokemon.query.filter_by(id=id).first()
    return render_template('editar.html', titulo = 'Editando pokemon', poke=poki)



@app.route('/atualizar', methods=['POST',])
def atualizar():
    poke = Pokemon.query.filter_by(id=request.form['id']).first()
    poke.nome = request.form['nome']
    poke.tipo1 = request.form['tipo1']
    poke.tipo2 = request.form['tipo2']
    db.session.add(poke)
    db.session.commit()

    return redirect(url_for('index'))


@app.route('/deletar/<int:id>')
def deletar(id):
    if 'usuario_logado' not in session or session['usuario_logado'] == None:
        return redirect(url_for('login', proxima=url_for('deletar')))
    Pokemon.query.filter_by(id=id).delete()

    db.session.commit()
    flash('Pokemon deletado')
    
    return redirect(url_for('index'))

@app.route('/login')
def login():
    proxima = request.args.get('proxima')
    return render_template('login.html', proxima = proxima if proxima != None else url_for('novo') )


@app.route('/autenticar', methods=['POST',])
def autenticar():
    usuario = Usuarios.query.filter_by(nick = request.form['usuario']).first()
    if usuario: 
        if request.form['senha'] == usuario.senha:
            session['usuario_logado'] = usuario.nick
            flash(session['usuario_logado'] + 'logado com sucesso!')
            proxima_pagina = request.form['proxima']
            return redirect(proxima_pagina)
    flash('Usuário não logado.')
    return redirect(url_for('login'))


@app.route('/logout')
def logout():
    session['usuario_logado'] = None    
    flash('Logout efetuado com sucesso!')
    return redirect(url_for('index'))