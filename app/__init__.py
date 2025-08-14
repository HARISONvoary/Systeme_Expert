# from flask import Flask

# def create_app():
#     app = Flask(__name__)
    
#     with app.app_context():
#         from . import routes

#     return app
from flask import Flask

def create_app():
    app = Flask(__name__)

    from . import routes
    routes.init_routes(app)

    return app