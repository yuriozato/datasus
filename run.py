from app import create_app

app = create_app()

if __name__ == '__main__':
    with app.app_context():
        print("\n ROTAS REGISTRADAS:")
        for rule in app.url_map.iter_rules():
            methods = ','.join(sorted(rule.methods - {'HEAD', 'OPTIONS'}))
            print(f"{rule.endpoint:40s} {methods:10s} {rule.rule}")
    app.run()