from flask import Flask, render_template, jsonify, request, redirect, url_for
import sqlite3
from datetime import datetime
import requests
from config import API_KEY_USDA

app = Flask(__name__)

# Configurações do banco de dados
DATABASE = 'fitfy.db'

# Inicializar o banco de dados
def init_db():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    # Criar tabela de pratos
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS dishes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            restaurant TEXT NOT NULL,
            objective TEXT NOT NULL,
            rating REAL NOT NULL,
            protein INTEGER NOT NULL,
            calories INTEGER NOT NULL,
            price REAL NOT NULL,
            cost_benefit TEXT NOT NULL,
            description TEXT NOT NULL,
            order_url TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    # Criar tabela de objetivos
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS objectives (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            label TEXT NOT NULL,
            icon TEXT NOT NULL,
            description TEXT NOT NULL
        )
    ''')

    # Criar tabela de analytics (cliques)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS clicks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            dish_id INTEGER,
            dish_name TEXT,
            restaurant TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    conn.commit()
    conn.close()

# Preencher dados iniciais
def seed_data():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute('SELECT COUNT(*) FROM dishes')
    if cursor.fetchone()[0] > 0:
        conn.close()
        return

    objectives = [
        ('emagrecer', 'Perder Peso', 'fa-weight', 'Focado em baixas calorias e alto valor nutricional'),
        ('ganhar-massa', 'Ganhar Massa', 'fa-dumbbell', 'Prioriza alta proteína e calorias adequadas'),
        ('manter-saude', 'Manter Saúde', 'fa-heart', 'Equilibrado para manutenção do peso e saúde')
    ]

    cursor.executemany('''
        INSERT INTO objectives (name, label, icon, description)
        VALUES (?, ?, ?, ?)
    ''', objectives)

    dishes = [
        ('Salada Power Bowl', 'Green Kitchen', 'emagrecer', 4.8, 25, 320, 28.90, 'high',
         'Mix de folhas verdes, frango grelhado, quinoa e vegetais frescos',
         'https://www.ifood.com.br/delivery/campinas-sp/green-kitchen'),

        ('Peito de Frango com Batata Doce', 'Fit Food', 'ganhar-massa', 4.7, 45, 480, 35.90, 'high',
         'Peito de frango grelhado, batata doce assada e legumes',
         'https://www.ifood.com.br/delivery/campinas-sp/fit-food'),

        ('Salmão com Legumes', 'Healthy Bite', 'manter-saude', 4.9, 35, 380, 42.90, 'medium',
         'Salmão grelhado com legumes salteados e arroz integral',
         'https://www.ifood.com.br/delivery/campinas-sp/healthy-bite'),

        ('Wrap Vegetariano', 'Veggie House', 'emagrecer', 4.5, 18, 280, 24.90, 'high',
         'Wrap integral com hummus, vegetais frescos e sementes',
         'https://www.ifood.com.br/delivery/campinas-sp/veggie-house'),

        ('Filé Mignon com Risoto', 'Protein House', 'ganhar-massa', 4.6, 50, 520, 48.90, 'medium',
         'Filé mignon grelhado com risoto de cogumelos',
         'https://www.ifood.com.br/delivery/campinas-sp/protein-house'),

        ('Tábua de Frutas e Iogurte', 'Fresh Corner', 'manter-saude', 4.4, 15, 250, 19.90, 'high',
         'Seleção de frutas da estação com iogurte natural',
         'https://www.ifood.com.br/delivery/campinas-sp/fresh-corner')
    ]

    cursor.executemany('''
        INSERT INTO dishes (title, restaurant, objective, rating, protein, calories, price, cost_benefit, description, order_url)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', dishes)

    conn.commit()
    conn.close()

# Helper para abrir conexão
def get_db_conn():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

# Rotas principais
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/dishes')
def get_dishes():
    objective = request.args.get('objective', 'all')

    conn = get_db_conn()
    cursor = conn.cursor()

    if objective == 'all':
        cursor.execute('SELECT * FROM dishes ORDER BY rating DESC')
    else:
        cursor.execute('SELECT * FROM dishes WHERE objective = ? ORDER BY rating DESC', [objective])

    dishes = [dict(row) for row in cursor.fetchall()]
    conn.close()

    return jsonify(dishes)

@app.route('/api/objectives')
def get_objectives():
    conn = get_db_conn()
    cursor = conn.cursor()

    cursor.execute('SELECT * FROM objectives')
    objectives = [dict(row) for row in cursor.fetchall()]
    conn.close()

    return jsonify(objectives)

@app.route('/api/dishes/<int:dish_id>')
def get_dish(dish_id):
    conn = get_db_conn()
    cursor = conn.cursor()

    cursor.execute('SELECT * FROM dishes WHERE id = ?', [dish_id])
    dish = cursor.fetchone()
    conn.close()

    if dish:
        return jsonify(dict(dish))
    else:
        return jsonify({'error': 'Prato não encontrado'}), 404

# Registro de cliques no banco (analytics)
@app.route('/api/analytics/redirect', methods=['POST'])
def track_redirect():
    data = request.json or {}
    dish_id = data.get('dish_id')
    dish_name = data.get('dish_name')
    restaurant = data.get('restaurant')

    conn = get_db_conn()
    cursor = conn.cursor()

    cursor.execute('''
        INSERT INTO clicks (dish_id, dish_name, restaurant)
        VALUES (?, ?, ?)
    ''', (dish_id, dish_name, restaurant))

    conn.commit()
    conn.close()

    return jsonify({'status': 'success', 'message': 'Redirecionamento salvo no banco'})

# Página admin para visualizar cliques
@app.route('/admin/clicks')
def view_clicks():
    conn = get_db_conn()
    cursor = conn.cursor()

    cursor.execute('SELECT * FROM clicks ORDER BY created_at DESC')
    clicks = [dict(row) for row in cursor.fetchall()]
    conn.close()

    return render_template('clicks.html', clicks=clicks)

# Página admin simples para listar/adicionar/remover pratos
@app.route('/admin/dishes', methods=['GET', 'POST'])
def admin_dishes():
    conn = get_db_conn()
    cursor = conn.cursor()

    if request.method == 'POST':
        data = request.form
        cursor.execute('''
            INSERT INTO dishes (title, restaurant, objective, rating, protein, calories, price, cost_benefit, description, order_url)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            data.get('title'),
            data.get('restaurant'),
            data.get('objective'),
            float(data.get('rating') or 0),
            int(data.get('protein') or 0),
            int(data.get('calories') or 0),
            float(data.get('price') or 0),
            data.get('cost_benefit') or 'medium',
            data.get('description') or '',
            data.get('order_url') or '#'
        ))
        conn.commit()
        conn.close()
        return redirect(url_for('admin_dishes'))

    cursor.execute('SELECT * FROM dishes ORDER BY created_at DESC')
    dishes = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return render_template('admin_dishes.html', dishes=dishes)

@app.route('/admin/dishes/delete/<int:dish_id>', methods=['POST'])
def delete_dish(dish_id):
    conn = get_db_conn()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM dishes WHERE id = ?', (dish_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('admin_dishes'))

# 🚀 NOVA ROTA — CONSULTA À API USDA
@app.route('/api/usda/search')
def usda_search():
    query = request.args.get("q", "")
    if not query:
        return jsonify({"error": "Você precisa enviar ?q=nome_do_alimento"}), 400

    url = f"https://api.nal.usda.gov/fdc/v1/foods/search?query={query}&api_key={API_KEY_USDA}"

    response = requests.get(url)
    return jsonify(response.json())

# Inicializar
if __name__ == '__main__':
    init_db()
    seed_data()

    print("🚀 Fitfy Flask iniciado!")
    print("Acesse: http://localhost:5000")

    app.run(debug=True, host='0.0.0.0', port=5000)
