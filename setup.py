from setuptools import setup, find_packages

setup(
    name="web-monitor",
    version="1.0.0",
    author="Tu Nombre",
    description="Sistema de monitoreo de páginas web con notificaciones por correo",
    packages=find_packages(),
    install_requires=[
        "requests>=2.31.0",
        "python-dotenv>=1.0.0",
        "schedule>=1.2.0",
    ],
    entry_points={
        "console_scripts": [
            "web-monitor=app.main:main",
        ],
    },
    python_requires=">=3.8",
)