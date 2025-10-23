"""
This module takes care of starting the API Server, Loading the DB and Adding the endpoints
"""
import os
from flask import Flask, request, jsonify, url_for
from flask_migrate import Migrate
from flask_swagger import swagger
from flask_cors import CORS
from utils import APIException, generate_sitemap
from admin import setup_admin
from models import db, User, Planeta, Personaje, Nave, PersonajeFav, PlanetaFav, NaveFav
#from models import Person

app = Flask(__name__)
app.url_map.strict_slashes = False

db_url = os.getenv("DATABASE_URL")
if db_url is not None:
    app.config['SQLALCHEMY_DATABASE_URI'] = db_url.replace("postgres://", "postgresql://")
else:
    app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:////tmp/test.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

MIGRATE = Migrate(app, db)
db.init_app(app)
CORS(app)
setup_admin(app)

# Handle/serialize errors like a JSON object
@app.errorhandler(APIException)
def handle_invalid_usage(error):
    return jsonify(error.to_dict()), error.status_code

# generate sitemap with all your endpoints
@app.route('/')
def sitemap():
    return generate_sitemap(app)

@app.route('/users', methods=['GET'])
def handle_hello():
    users = User.query.all()
    users_serialized = []
    for user in users:
        users_serialized.append(user.serialize())
    response_body = {
        "Lista de Usuarios": users_serialized
    }
    return jsonify(response_body), 200

@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    varUser = User.query.get(user_id)
    print(varUser)
    if varUser is None:
       return ({'msg': f'El usuario con ID {user_id} no existe'}), 404
    print(varUser.email)
    user_serialized = varUser.serialize()
    print(user_serialized)
    response_body = {
        "Datos del Usuario": user_serialized
    }
    return jsonify(response_body), 200

@app.route('/personajes', methods=['GET'])
def get_personajes():
    varPersonajes = Personaje.query.all()
    personajes_serialized = []
    for cicloFor_varPersonajes in varPersonajes:
        personajes_serialized.append(cicloFor_varPersonajes.serialize())
    response_body = {
        "Lista de Personajes": personajes_serialized
    }
    return jsonify(response_body), 200

@app.route('/personajes/<int:personaje_id>', methods=['GET'])
def get_peronsaje(personaje_id):
    varPersonaje = Personaje.query.get(personaje_id)
    print(varPersonaje)
    if varPersonaje is None:
       return ({'msg': f'El Personaje con ID {personaje_id} no existe'}), 404
    print(varPersonaje.cargo_rango)
    personaje_serialized = varPersonaje.serialize()
    print(personaje_serialized)
    response_body = {
        "Datos del Personaje": personaje_serialized
    }
    return jsonify(response_body), 200

@app.route('/planetas', methods=['GET'])
def get_planetas():
    varPlanetas = Planeta.query.all()
    planetas_serialized = []
    for cicloFor_varPlanetas in varPlanetas:
        planetas_serialized.append(cicloFor_varPlanetas.serialize())
    response_body = {
        "Lista de Planetas": planetas_serialized
    }
    return jsonify(response_body), 200

@app.route('/planetas/<int:planeta_id>', methods=['GET'])
def get_planeta(planeta_id):
    varPlaneta = Planeta.query.get(planeta_id)
    print(varPlaneta)
    if varPlaneta is None:
       return ({'msg': f'El Planeta con ID {planeta_id} no existe'}), 404
    print(varPlaneta.extension)
    planeta_serialized = varPlaneta.serialize()
    print(planeta_serialized)
    response_body = {
        "Datos del Planeta": planeta_serialized
    }
    return jsonify(response_body), 200

@app.route('/naves', methods=['GET'])
def get_naves():
    varNaves = Nave.query.all()
    naves_serialized = []
    for cicloFor_varNaves in varNaves:
        naves_serialized.append(cicloFor_varNaves.serialize())
    response_body = {
        "Lista de Naves": naves_serialized
    }
    return jsonify(response_body), 200

@app.route('/naves/<int:nave_id>', methods=['GET'])
def get_nave(nave_id):
    varNave = Nave.query.get(nave_id)
    print(varNave)
    if varNave is None:
       return ({'msg': f'La Nave con ID {nave_id} no existe'}), 404
    print(varNave.modelo)
    nave_serialized = varNave.serialize()
    print(nave_serialized)
    response_body = {
        "Datos de la Nave": nave_serialized
    }
    return jsonify(response_body), 200

@app.route('/users/<int:user_id>/favoritos', methods=['GET'])
def get_favoritos(user_id):
    varUser = User.query.get(user_id)
    print(varUser)
    if varUser is None:
       return ({'msg': f'El usuario con ID {user_id} no existe'}), 404
    varPersonajes_like = varUser.personajes_like
    varNaves_like = varUser.naves_like
    varPlanetas_like = varUser.planetas_like
    lista_favoritos_serialized = []
    
    for cicloFor_varPersonjes_like in varPersonajes_like:
        tabla_personajes_like = cicloFor_varPersonjes_like.personaje_liked.serialize()
        lista_favoritos_serialized.append(tabla_personajes_like)
    for cicloFor_varNaves_like in varNaves_like:
        tabla_naves_like = cicloFor_varNaves_like.nave_liked.serialize()
        lista_favoritos_serialized.append(tabla_naves_like)
    for cicloFor_varPlaneta_like in varPlanetas_like:
        tabla_planetas_like = cicloFor_varPlaneta_like.planeta_liked.serialize()
        lista_favoritos_serialized.append(tabla_planetas_like)

    response_body = {
        "Lista de todos los Favoritos del usario": lista_favoritos_serialized
    }
    return jsonify(response_body), 200

@app.route('/users/<int:user_id>/favoritos/planetas/<int:planeta_id>', methods=['POST'])
def agregar_planeta_fav(user_id, planeta_id):
    varUser = User.query.get(user_id)
    varPlaneta = Planeta.query.get(planeta_id)

    if varUser is None:
        return jsonify({'msg': f'Usuario con ID {user_id} no existe'}), 404
    if varPlaneta is None:
        return jsonify({'msg': f'Planeta con ID {planeta_id} no existe'}), 404

    new_planet = PlanetaFav(usuario_id_planeta=user_id, planet_id=planeta_id)
    db.session.add(new_planet)
    db.session.commit()
    return jsonify({'msg': f'Se ha agregado el Planeta {varPlaneta.nombre} correctamente en el Usuario {varUser.nombre}', 
                    'Nuevo favorito': new_planet.serialize()}), 200

@app.route('/users/<int:user_id>/favoritos/personajes/<int:personaje_id>', methods=['POST'])
def agregar_personaje_fav(user_id, personaje_id):
    varUser = User.query.get(user_id)
    varPersonaje = Personaje.query.get(personaje_id)

    if varUser is None:
        return jsonify({'msg': f'Usuario con ID {user_id} no existe'}), 404
    if varPersonaje is None:
        return jsonify({'msg': f'Personaje con ID {personaje_id} no existe'}), 404

    new_people = PersonajeFav(usuario_id=user_id, character_id=personaje_id)
    db.session.add(new_people)
    db.session.commit()
    return jsonify({'msg': f'Se ha agregado el Personaje {varPersonaje.nombre} correctamente en el Usuario {varUser.nombre}', 
                    'Nuevo favorito': new_people.serialize()}), 200

@app.route('/users/<int:user_id>/favoritos/naves/<int:nave_id>', methods=['POST'])
def agregar_nave_fav(user_id, nave_id):
    varUser = User.query.get(user_id)
    varNave = Nave.query.get(nave_id)

    if varUser is None:
        return jsonify({'msg': f'Usuario con ID {user_id} no existe'}), 404
    if varNave is None:
        return jsonify({'msg': f'Nave con ID {nave_id} no existe'}), 404

    new_starship = NaveFav(usuario_id_nave=user_id, starship_id=nave_id)
    db.session.add(new_starship)
    db.session.commit()
    return jsonify({'msg': f'Se ha agregado la nave {varNave.nombre} correctamente en el Usuario {varUser.nombre}', 
                    'Nuevo favorito': new_starship.serialize()}), 200

@app.route('/planetas/<int:planeta_id>', methods=['PUT'])
def editar_planeta(planeta_id):
    varPlaneta = Planeta.query.get(planeta_id)
    if varPlaneta is None:
        return jsonify({'msg': f'Planeta con ID {planeta_id} no existe'}), 404

    body = request.get_json(silent=True)
    if body is None:
        return jsonify({'msg': 'No se encuentra body, no hay datos que actualizar'}), 400
    
    if "nombre" in body:
        varPlaneta.nombre = body["nombre"]
    if "extension" in body:
        varPlaneta.extension = body["extension"]
    if "ubicacion_galaxia" in body:
        varPlaneta.ubicacion_galaxia = body["ubicacion_galaxia"]
    db.session.commit()

    return jsonify({'msg':'se ha editado Correctamente', 'planeta': varPlaneta.serialize()}), 202

@app.route('/naves/<int:nave_id>', methods=['PUT'])
def editar_nave(nave_id):
    varNave = Nave.query.get(nave_id)
    if varNave is None:
        return jsonify({'msg': f'La nave con ID {nave_id} no existe'}), 404

    body = request.get_json(silent=True)
    if body is None:
        return jsonify({'msg': 'No se encuentra body, no hay datos que actualizar'}), 400
    
    if "nombre" in body:
        varNave.nombre = body["nombre"]
    if "modelo" in body:
        varNave.modelo = body["modelo"]
    if "velocidad" in body:
        varNave.velocidad = body["velocidad"]
    if "salto_hiperespacio" in body:
        varNave.salto_hiperespacio = body["salto_hiperespacio"]
    db.session.commit()

    return jsonify({'msg':'se ha editado Correctamente', 'Nave': varNave.serialize()}), 202

@app.route('/personajes/<int:personaje_id>', methods=['PUT'])
def editar_personaje(personaje_id):
    varPersonaje = Personaje.query.get(personaje_id)
    if varPersonaje is None:
        return jsonify({'msg': f'El Personaje con ID {personaje_id} no existe'}), 404

    body = request.get_json(silent=True)
    if body is None:
        return jsonify({'msg': 'No se encuentra body, no hay datos que actualizar'}), 400
    
    if "nombre" in body:
        varPersonaje.nombre = body["nombre"]
    if "estatura" in body:
        varPersonaje.estatura = body["estatura"]
    if "peso" in body:
        varPersonaje.peso = body["peso"]
    if "piloto" in body:
        varPersonaje.piloto = body["piloto"]
    db.session.commit()

    return jsonify({'msg':'se ha editado Correctamente', 'Personaje': varPersonaje.serialize()}), 202

@app.route('/users/<int:user_id>/favoritos/planetas/<int:planeta_id>', methods=['DELETE'])
def eliminar_planeta_fav(user_id, planeta_id):
    varUser = User.query.get(user_id)
    if varUser is None:
        return jsonify({'msg': f'El usuario con ID {user_id} no existe'}), 404
    
    varPlanetaFav = PlanetaFav.query.filter_by(usuario_id_planeta=user_id, planet_id=planeta_id).first()
    if varPlanetaFav is None:
        return jsonify({'msg': 'El planeta no está en favoritos'}), 404
    
    db.session.delete(varPlanetaFav)
    db.session.commit()

    return jsonify({'msg': f'El planeta con ID {planeta_id} fue eliminado de los favoritos del usuario {user_id}'}), 200

@app.route('/users/<int:user_id>/favoritos/personajes/<int:personaje_id>', methods=['DELETE'])
def eliminar_personaje_fav(user_id, personaje_id):
    varUser = User.query.get(user_id)
    if varUser is None:
        return jsonify({'msg': f'El usuario con ID {user_id} no existe'}), 404
    
    varPersonajeFav = PersonajeFav.query.filter_by(usuario_id=user_id, character_id=personaje_id).first()
    if varPersonajeFav is None:
        return jsonify({'msg': 'El personaje no está en favoritos'}), 404
    
    db.session.delete(varPersonajeFav)
    db.session.commit()

    return jsonify({'msg': f'El personaje con ID {personaje_id} fue eliminado de los favoritos del usuario {user_id}'}), 200

@app.route('/users/<int:user_id>/favoritos/naves/<int:nave_id>', methods=['DELETE'])
def eliminar_nave_fav(user_id, nave_id):
    varUser = User.query.get(user_id)
    if varUser is None:
        return jsonify({'msg': f'El usuario con ID {user_id} no existe'}), 404

    varNaveFav = NaveFav.query.filter_by(usuario_id_nave=user_id, starship_id=nave_id).first()
    if varNaveFav is None:
        return jsonify({'msg': 'La nave no está en favoritos'}), 404

    db.session.delete(varNaveFav)
    db.session.commit()

    return jsonify({'msg': f'La nave con ID {nave_id} fue eliminada de los favoritos del usuario {user_id}'}), 200

#Este Endpoint tambien es un ejemplo solo piden el POST para agregar favoritos a los planetas, naves y personajes
@app.route('/user', methods=['POST'])
def agregar_usuario():
    body = request.get_json(silent=True)
    print(body)
    if body is None:
        return jsonify({'msg': 'El probelma es que no hay informacion en el body'}), 400
    if 'nombre' not in body:
        return jsonify({'msg': 'Debes colocar un nombre de usuario'}), 400
    if 'email' not in body:
        return jsonify({'msg': 'El e-mail es obligatorio'}), 400
    if 'password' not in body:
        return jsonify({'msg': 'Debes escribir una contraseña para tu usuario'}), 400
    
    new_user = User()
    new_user.nombre = body['nombre']
    new_user.email = body['email']
    new_user.password = body['password']
    new_user.active = True
    db.session.add(new_user)
    db.session.commit()
    return jsonify({'msg': 'Se ha agregado el usuario correctamente', 'user': new_user.serialize()}), 200
#Fin del Ejemplo

#Este es un ejemplo porque no nos piden que muestre los favoritos por tabla sino todos los favoritos de un personaje
@app.route('/personajes_favoritos/<int:user_id>', methods=['GET'])
def get_personajes_fav(user_id):
    varUser = User.query.get(user_id)
    print(varUser)
    if varUser is None:
       return ({'msg': f'El usuario con ID {user_id} no existe'}), 404
    varPersonajes_like = varUser.personajes_like
    lista_personaje_liked_serialized = []
    for registro in varPersonajes_like:
        tabla_personajes_like = registro.personaje_liked.serialize()
        lista_personaje_liked_serialized.append(tabla_personajes_like)
    print(varPersonajes_like[1])
    print(varPersonajes_like[1].personaje_liked.serialize())
    return ({'msg': 'Todo salió bien',
              'Personajes_Favoritos': lista_personaje_liked_serialized}), 200
# Fin del Ejemplo

# this only runs if `$ python src/app.py` is executed
if __name__ == '__main__':
    PORT = int(os.environ.get('PORT', 3000))
    app.run(host='0.0.0.0', port=PORT, debug=False)
