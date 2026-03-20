from flask import jsonify


def success(data, status=200):
    return jsonify({'data': data, 'error': None, 'status': status}), status


def error(message, status=400):
    return jsonify({'data': None, 'error': message, 'status': status}), status
