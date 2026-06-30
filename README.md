# Aplicación Python con Formulario

Pequeña aplicación web en Python usando Flask para capturar datos de empleados.

## Contenido

- `main.py` — punto de entrada para iniciar la app Flask
- `web_app.py` — define la aplicación y las rutas
- `form_logic.py` — clase y lógica de validación en POO
- `templates/form.html` — formulario web y vista de resumen
- `static/css/style.css` — estilos propios para el formulario
- `.github/workflows/python-app.yml` — CI con GitHub Actions

## Requisitos

Instala dependencias con:

```bash
python -m pip install -r requirements.txt
```

## Ejecutar localmente

```bash
cd d:\proyectophyton
python main.py
```

Luego abre:

```text
http://127.0.0.1:5000
```

## Validaciones

El formulario verifica que:

- El nombre no esté vacío
- El correo tenga formato válido
- La edad sea un número mayor o igual a 18
- El salario mensual sea un número positivo
- El mensaje tenga al menos 10 caracteres

## Deploy con GitHub Actions

Cada vez que haces `push` o `pull request` a la rama `main`, GitHub Actions ejecuta:

- Instalación de dependencias
- Compilación de los archivos Python
- Prueba rápida de que la aplicación se crea correctamente

## Despliegue en Heroku / Render / Railway

Para desplegar en plataformas como Heroku, Render o Railway, agrega el archivo `Procfile` con el contenido:

```text
web: gunicorn main:app --log-file -
```

Asegúrate de instalar las dependencias antes del deploy:

```bash
python -m pip install -r requirements.txt
```

Luego sube el proyecto al repositorio y conecta la app en la plataforma.

## Notas

Si quieres desplegar en un servicio como Heroku, Render o Railway, puedes usar el mismo flujo de GitHub Actions como punto de partida.
