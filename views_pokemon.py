from flask import render_template, request, redirect, session, flash, url_for, send_from_directory
from app import app, db
from models import Pokemon
from helpers import FormularioPokemon
from markupsafe import Markup
from views_user import *

@app.route('/')
def index():
    lista = Pokemon.query.order_by(Pokemon.id)
    return render_template('lista.html', titulo = 'Pokedex', poken = lista)


@app.route('/new')
def novo():
    if 'usuario_logado' not in session or session['usuario_logado'] == None:
        return redirect(url_for('login', proxima=url_for('novo')))
    form = FormularioPokemon()
    return render_template('form.html', titulo = 'Adicione um novo Pokemon', form = form)


@app.route('/criar', methods=['POST',])
def criar():

    form = FormularioPokemon(request.form)

    if form.validate_on_submit():
        return redirect(url_for('novo'))

    nome = form.nome.data
    tipo1 = form.tipo1.data
    tipo2 = form.tipo2.data
    pokemon = Pokemon.query.filter_by(nome = nome).first()

    if pokemon == False:
        flash('Pokemon já existe!') 
        return redirect(url_for('index'))
    
    novo_pokemon = Pokemon(nome = nome, tipo1 = tipo1, tipo2 = tipo2)
    db.session.add(novo_pokemon)
    db.session.commit()

    return redirect(url_for('index'))


@app.route('/editar/<int:id>')
def editar(id):
    if 'usuario_logado' not in session or session['usuario_logado'] == None:
        return redirect(url_for('login', proxima = url_for('editar' , id=id)))
    poki = Pokemon.query.filter_by(id=id).first()
    form = FormularioPokemon()
    form.nome.data = poki.nome
    form.tipo1.data = poki.tipo1
    form.tipo2.data = poki.tipo2  
    return render_template('editar.html', titulo = 'Editando pokemon', id=id, form=form,)



@app.route('/atualizar', methods=['POST',])
def atualizar():
    form = FormularioPokemon(request.form)

    if form.validate_on_submit():

        poke = Pokemon.query.filter_by(id=request.form['id']).first()
        poke.nome = form.nome.data
        poke.tipo1 = form.tipo1.data
        poke.tipo2 = form.tipo2.data    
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

