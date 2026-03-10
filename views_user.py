from flask import render_template, request, redirect, session, flash, url_for, send_from_directory
from app import app, db
from helpers import FormularioPokemon, FormularioUsuario
from models import Pokemon, Usuarios
from flask_bcrypt import check_password_hash


@app.route('/login')
def login():
    proxima = request.args.get('proxima')
    form = FormularioUsuario()
    return render_template('login.html', proxima = proxima if proxima != None else url_for('novo'), form = form )


@app.route('/autenticar', methods=['POST',])
def autenticar():
    form = FormularioUsuario(request.form)
    usuario = Usuarios.query.filter_by(nick = form.nick.data).first()
    senha = check_password_hash(usuario.senha, form.senha.data)
    if usuario and senha: 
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

