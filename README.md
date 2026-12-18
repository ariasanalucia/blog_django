# Proyecto final

## DESCRIPCION DEL PROYECTO
en este trabajo final trbaje y desarrolle un blog utilizando Python y Django, que van a permitir a los usuarios registrarse, iniciar sesion y realizar publicaciones.

## FUNCIONALIDADES
el usuario podra:
- registrarse
- iniciar y cierrar de sesion.
- acceder al perfil de usuario.
- visualizar listado y en detalle las publicaciones.
-crear, editar y eliminar las publicaciones.
- Cargar imagenes.

## TECNOLOGIAS UTILIZADAS
-Python
-Django
-SQLite
-HTML
-CSS

## INSTRUCCIONES PARA LA INSTALACION
1. Clonar el repositorio.
2. Ingresar a la carpeta del proyecto.
3. crear el entorno virtual: `py -m venv venv`
4. activar el entorno virtual: `.\venv\Scripts\Activate.ps1`
5. instalar las dependencias: `pip install -r requirements.txt`
6. aplicar las migraciones: `python manage.py migrate`
7. iniciar el servidor: `python manage.py runserver`
8. ingresar a http://127.0.0.1:8000/

## PANEL DE ADM.

Para crear un superusuario: `python manage.py createsuperuser`

Ingresar a http://127.0.0.1:8000/admin/

## Variables de entorno

Se incluye el archivo `.env.example` como referencia.
Para desarrollo local no es necesario configurar una clave adicional. Para producción se debe configurar una clave segura mediante la variable `DJANGO_SECRET_KEY`.

## CREADO POR: 

- Ana Lucía Arias -

:)))