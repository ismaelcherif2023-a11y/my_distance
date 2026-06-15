from flask import Flask, request, render_template, jsonify
from math import sqrt
from datetime import datetime

app = Flask('my_distance')

# Stockage en mémoire des distances calculées
distances = list()

def calculate_distance(start_point, end_point):
    """Calcule la distance euclidienne entre deux points 2D."""
    return sqrt((end_point[1] - start_point[1])**2 + (end_point[0] - start_point[0])**2)

def parse_point(point_str):
    """Convertit une chaîne 'x,y' en liste d'entiers."""
    return list(map(int, point_str.split(',')[0:2]))

@app.route('/', methods=['GET', 'POST'])
def html_calculate():
    # Afficher la page vide en GET
    if request.method == 'GET':
        return render_template('index.html', result=None)
    # Calculer la distance en POST
    if request.method == 'POST':
        start_point = parse_point(request.form['apoint'])
        end_point = parse_point(request.form['bpoint'])
        distance = calculate_distance(start_point, end_point)
        result = {
            'requested_at': str(datetime.now()),
            'result_distance': distance,
            'start_point': start_point,
            'end_point': end_point
        }
        distances.append(result)
        return render_template('index.html', result=result)

@app.route('/api')
def index():
    return jsonify({})

@app.route('/api/distances', methods=['GET'])
def already_calculated():
    """Retourne la liste de toutes les distances déjà calculées."""
    return jsonify(list(map(lambda x: {
        'requested_at': str(x['requested_at']),
        'result_distance': x['result_distance'],
        'start_point': x['start_point'],
        'end_point': x['end_point']
    }, distances)))

@app.route('/api/distance', methods=['POST'])
def calculate():
    """Calcule la distance entre deux points via l'API JSON."""
    start_point = parse_point(request.json['start_point'])
    end_point = parse_point(request.json['end_point'])
    distance = calculate_distance(start_point, end_point)
    result = {
        'requested_at': str(datetime.now()),
        'result_distance': distance,
        'start_point': start_point,
        'end_point': end_point
    }
    distances.append(result)
    return jsonify(result)