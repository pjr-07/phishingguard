from app.init import create_app

app = create_app()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(__import__('os').getenv('FLASK_PORT', '5000')), debug=False)
