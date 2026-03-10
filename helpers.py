import os
from flask_wtf import FlaskForm
from wtforms import StringField, validators, SubmitField, PasswordField
from app import app

class FormularioPokemon(FlaskForm):
    nome = StringField('Nome do pokemon', [validators.data_required()], [validators.length(min=1,max=50)])
    tipo1 = StringField('Tipo 1', [validators.data_required()], [validators.length(min=1, max=40)])
    tipo2 = StringField('Tipo 2', [validators.data_required()], [validators.length(min=1, max=40)])
    registrar = SubmitField('Registrar')

class FormularioUsuario(FlaskForm):
    nick = StringField('Nome do usuário', [validators.data_required()], [validators.length(min=1, max = 8)])
    senha = PasswordField('Senha', [validators.data_required()], [validators.length(min=1, max = 100)] )
    login = SubmitField('Entrar')