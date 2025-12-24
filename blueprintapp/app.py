from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy()

def create_app():
    app = Flask(__name__,template_folder='templates')
    app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:12345@localhost/flask_library_management'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SQLALCHEMY_ECHO']=False

    db.init_app(app)

    #import and register all blueprints
    from blueprintapp.core.routes import core
    from blueprintapp.books.routes import books
    from blueprintapp.members.routes import members
    
    app.register_blueprint(core,url_prefix='/')
    app.register_blueprint(books,url_prefix='/books')
    app.register_blueprint(members,url_prefix='/members')


    migrate = Migrate(app,db)

    return app
    