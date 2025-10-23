import os
from flask_admin import Admin
from models import db, User, Planeta, Personaje, Nave, PersonajeFav, PlanetaFav, NaveFav
from flask_admin.contrib.sqla import ModelView

class UserModelView(ModelView):
    column_auto_select_related = True
    column_list = ['id', 'nombre', 'email', 'password', 'active', 'personajes_like', 'planetas_like', 'naves_like']

class PlanetaModelView(ModelView):
    column_auto_select_related = True
    column_list = ['planeta_id', 'nombre', 'extension', 'ubicacion', 'users_liked_planeta']

class PersonajeModelView(ModelView):
    column_auto_select_related = True
    column_list = ['personaje_id', 'nombre', 'cargo', 'estatura', 'peso', 'piloto', 'users_liked']

class NaveModelView(ModelView):
    column_auto_select_related = True
    column_list = ['nave_id', 'nombre', 'modelo', 'velocidad', 'salto_hiperespacio', 'users_liked_nave']

class PlanetaFavModelView(ModelView):
    column_auto_select_related = True
    column_list = ['planeta_fav_id', 'user_like_planeta', 'planeta_liked',]

class PersonajeFavModelView(ModelView):
    column_auto_select_related = True
    column_list = ['personaje_fav_id', 'user_like', 'personaje_liked']

class NaveFavModelView(ModelView):
    column_auto_select_related = True
    column_list = ['nave_fav_id', 'user_like_nave', 'nave_liked',]

def setup_admin(app):
    app.secret_key = os.environ.get('FLASK_APP_KEY', 'sample key')
    app.config['FLASK_ADMIN_SWATCH'] = 'cerulean'
    admin = Admin(app, name='4Geeks Admin', template_mode='bootstrap3')

    
    # Add your models here, for example this is how we add a the User model to the admin
    admin.add_view(UserModelView(User, db.session))
    admin.add_view(PlanetaModelView(Planeta, db.session))
    admin.add_view(PersonajeModelView(Personaje, db.session))
    admin.add_view(NaveModelView(Nave, db.session))
    admin.add_view(PlanetaFavModelView(PlanetaFav, db.session))
    admin.add_view(PersonajeFavModelView(PersonajeFav, db.session))
    admin.add_view(NaveFavModelView(NaveFav, db.session))

    # You can duplicate that line to add mew models
    # admin.add_view(ModelView(YourModelName, db.session))