# banco/conexao.py — conexão com o banco de dados

import mysql.connector
from banco.config import CONFIG


def conectar():
    return mysql.connector.connect(**CONFIG)