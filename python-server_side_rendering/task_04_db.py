#!/usr/bin/python3
"""Module that displays product data from JSON, CSV or SQLite sources."""
import csv
import json
import os
import sqlite3

from flask import Flask, render_template, request

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def read_json():
    """Read the products from products.json and return them as a list."""
    with open(os.path.join(BASE_DIR, 'products.json')) as json_file:
        return json.load(json_file)


def read_csv():
    """Read the products from products.csv and return them as a list."""
    products = []
    with open(os.path.join(BASE_DIR, 'products.csv'), newline='') as csv_file:
        for row in csv.DictReader(csv_file):
            products.append({
                'id': int(row['id']),
                'name': row['name'],
                'category': row['category'],
                'price': float(row['price'])
            })
    return products


def read_sql():
    """Read the products from the SQLite database and return them."""
    db_path = os.path.join(BASE_DIR, 'products.db')
    conn = sqlite3.connect('file:{}?mode=ro'.format(db_path), uri=True)
    try:
        cursor = conn.execute(
            'SELECT id, name, category, price FROM Products'
        )
        return [
            {'id': row[0], 'name': row[1], 'category': row[2],
             'price': row[3]}
            for row in cursor.fetchall()
        ]
    finally:
        conn.close()


@app.route('/products')
def products():
    """Display the products of the chosen source, optionally by id."""
    source = request.args.get('source')
    product_id = request.args.get('id')

    try:
        if source == 'json':
            data = read_json()
        elif source == 'csv':
            data = read_csv()
        elif source == 'sql':
            data = read_sql()
        else:
            return render_template(
                'product_display.html', error='Wrong source'
            )
    except sqlite3.Error:
        return render_template('product_display.html', error='Database error')

    if product_id is not None:
        data = [item for item in data if str(item['id']) == product_id]
        if not data:
            return render_template(
                'product_display.html', error='Product not found'
            )

    return render_template('product_display.html', products=data)


if __name__ == '__main__':
    app.run(debug=True, port=5000)
