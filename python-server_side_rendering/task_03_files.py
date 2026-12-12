#!/usr/bin/python3
"""Module that displays product data read from JSON or CSV files."""
import csv
import json
import os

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


@app.route('/products')
def products():
    """Display the products of the chosen source, optionally by id."""
    source = request.args.get('source')
    product_id = request.args.get('id')

    if source == 'json':
        data = read_json()
    elif source == 'csv':
        data = read_csv()
    else:
        return render_template('product_display.html', error='Wrong source')

    if product_id is not None:
        data = [item for item in data if str(item['id']) == product_id]
        if not data:
            return render_template(
                'product_display.html', error='Product not found'
            )

    return render_template('product_display.html', products=data)


if __name__ == '__main__':
    app.run(debug=True, port=5000)
