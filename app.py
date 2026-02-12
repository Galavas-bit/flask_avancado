from flask import Flask, render_template, request, redirect, session, flash, url_for

app = Flask(__name__)
app.secret_key = 'snake'


class Poke:
    def __init__(self, nome, numero_pokedex, tipo_1, tipo_2):
        self.nome = nome
        self.numero_pokedex = numero_pokedex
        self.tipo_1 = tipo_1
        self.tipo_2 = tipo_2
    
inicial1 = Poke('Bulbassaur', '001', 'Grass', 'Poison')
inicial2 = Poke('Charmander', '004', 'Fire', 'None')
inicial3 = Poke('Squirtle', '007', 'Water', 'None')
pokemons = [inicial1, inicial2, inicial3]
    
class Usuario:
    def __init__(self, nome, nick, senha):
        self.nome = nome
        self.nick = nick
        self.senha = senha

usuario1 = Usuario('Gabriel', 'Galavas', '12345')
usuario2 = Usuario('Eu' , 'Eumesmo' , 'eudenovo')
    
usuarios = { 
        usuario1.nick: usuario1,
        usuario2.nick : usuario2 
        }

@app.route('/')
def index():

    return render_template('lista.html', titulo = 'Pokedex', lista = pokemons)


@app.route('/new')
def novo():
    if 'usuario_logado' not in session or session['usuario_logado'] == None:
        return redirect(url_for('login', proxima=url_for('new')))
    return render_template('form.html', titulo = 'Adicione um novo Pokemon')


@app.route('/criar', methods=['POST',])
def criar():
    nome = request.form['nome']
    numero = request.form['numero']
    tipo1 = request.form['tipo1']
    tipo2 = request.form['tipo2']
    pokemon = Poke(nome, numero, tipo1, tipo2)
    pokemons.append(pokemon)
    return redirect(url_for('index'))


@app.route('/login')
def login():
    proxima = request.args.get('proxima')
    return render_template('login.html', proxima = proxima)




@app.route('/autenticar', methods=['POST',])
def autenticar():
    if request.form['usuario'] in usuarios:
        usuario = usuarios[request.form['usuario']]
        if request.form['senha'] == usuario.senha:
            session['usuario_logado'] = usuario.nick
            flash(session['usuario_logado'] + 'logado com sucesso!')
            proxima_pagina = request.form['proxima']
            return redirect(proxima_pagina)
    else:
        flash('Usuário não logado.')
        return redirect(url_for('login'))


@app.route('/logout')
def logout():
    session['usuario_logado'] = None
    flash('Logout efetuado com sucesso!')
    return redirect(url_for('index'))

app.run(debug=True)