from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Boolean, Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship


db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'user'
    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(80), nullable=False)
    email: Mapped[str] = mapped_column(String, unique=True, nullable=False)
    password: Mapped[str] = mapped_column(String(16), nullable=False)
    active: Mapped[bool] = mapped_column(Boolean(), nullable=False)
    personajes_like: Mapped[list['PersonajeFav']] = relationship(back_populates='user_like')
    naves_like: Mapped[list['NaveFav']] = relationship(back_populates='user_like_nave')
    planetas_like: Mapped[list['PlanetaFav']] = relationship(back_populates='user_like_planeta')

    def __repr__(self):
        return f'{self.nombre}'
    
    def serialize(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "email": self.email
        }
    
class Planeta(db.Model):
    __tablename__ = 'planeta'
    planeta_id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String, nullable=False)
    extension: Mapped[int] = mapped_column(Integer, nullable=False)
    ubicacion_galaxia: Mapped[int] = mapped_column(Integer, unique=True, nullable=False)
    users_liked_planeta: Mapped[list['PlanetaFav']] = relationship(back_populates='planeta_liked')

    def __repr__(self):
        return f'{self.nombre}'
    
    def serialize(self):
        return {
            "planeta_id": self.planeta_id,
            "nombre": self.nombre,
            "extension": self.extension,
            "ubicacion_galaxia": self.ubicacion_galaxia
        }

class Personaje(db.Model):
    __tablename__ = 'personaje'
    personaje_id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(80), nullable=False)
    cargo_rango: Mapped[str] = mapped_column(String)
    estatura: Mapped[int] = mapped_column(Integer)
    peso: Mapped[int] = mapped_column(Integer)
    piloto: Mapped[bool] = mapped_column(Boolean, nullable=False)
    users_liked: Mapped[list['PersonajeFav']] = relationship(back_populates='personaje_liked')

    def __repr__(self):
        return f'{self.nombre}'
    
    def serialize(self):
        return {
            "personaje_id": self.personaje_id,
            "nombre": self.nombre,
            "estatura": self.estatura,
            "peso": self.peso,
            "piloto": self.piloto
        }

class Nave(db.Model):
    __tablename__ = 'nave'
    nave_id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(80), nullable=False)
    modelo: Mapped[str] = mapped_column(String, nullable=False)
    velocidad: Mapped[int] = mapped_column(Integer, nullable=False)
    salto_hiperespacio: Mapped[bool] = mapped_column(Boolean)
    users_liked_nave: Mapped[list['NaveFav']] = relationship(back_populates='nave_liked')

    def __repr__(self):
        return f'{self.nombre}'
    
    def serialize(self):
        return {
            "nave_id": self.nave_id,
            "nombre": self.nombre,
            "modelo": self.modelo,
            "velocidad": self.velocidad,
            "salto_hiperespacio": self.salto_hiperespacio
        }

class PersonajeFav(db.Model):
    __tablename__ = 'personaje_fav'
    personaje_fav_id: Mapped[int] = mapped_column(primary_key=True)
    usuario_id: Mapped[int] = mapped_column(ForeignKey('user.id'))
    user_like: Mapped['User'] = relationship(back_populates='personajes_like')
    character_id: Mapped[int] = mapped_column(ForeignKey('personaje.personaje_id'))
    personaje_liked: Mapped['Personaje'] = relationship(back_populates='users_liked')

    def __repr__(self):
        return f'User = {self.user_like} y Personaje = {self.personaje_liked}'
    
    def serialize(self):
        return {
            "id": self.personaje_fav_id,
            "usuario_id": self.usuario_id,
            "character_id": self.character_id
        }

class NaveFav(db.Model):
    __tablename__ = 'nave_fav'
    nave_fav_id: Mapped[int] = mapped_column(primary_key=True)
    usuario_id_nave: Mapped[int] = mapped_column(ForeignKey('user.id'))
    user_like_nave: Mapped['User'] = relationship(back_populates='naves_like')
    starship_id: Mapped[int] = mapped_column(ForeignKey('nave.nave_id'))
    nave_liked: Mapped['Nave'] = relationship(back_populates='users_liked_nave')

    def __repr__(self):
        return f'User = {self.user_like_nave} y Nave = {self.nave_liked}'
    
    def serialize(self):
        return {
            "id": self.nave_fav_id,
            "usuario_id": self.usuario_id_nave,
            "starship_id": self.starship_id
        }
    
class PlanetaFav(db.Model):
    __tablename__ = 'planeta_fav'
    planeta_fav_id: Mapped[int] = mapped_column(primary_key=True)
    usuario_id_planeta: Mapped[int] = mapped_column(ForeignKey('user.id'))
    user_like_planeta: Mapped['User'] = relationship(back_populates='planetas_like')
    planet_id: Mapped[int] = mapped_column(ForeignKey('planeta.planeta_id'))
    planeta_liked: Mapped['Planeta'] = relationship(back_populates='users_liked_planeta')

    def __repr__(self):
        return f'User = {self.user_like_planeta} y Planeta = {self.planeta_liked}'
    
    def serialize(self):
        return {
            "id": self.planeta_fav_id,
            "usuario_id_planeta": self.usuario_id_planeta,
            "planet_id": self.planet_id
        }