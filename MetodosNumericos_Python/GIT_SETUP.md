# Guía para crear el repositorio Git

## Una vez instalado Git, ejecuta estos comandos:

### 1. Configurar Git (solo la primera vez)
```bash
git config --global user.name "Tu Nombre"
git config --global user.email "tu.email@ejemplo.com"
```

### 2. Inicializar el repositorio
```bash
git init
```

### 3. Agregar todos los archivos
```bash
git add .
```

### 4. Hacer el primer commit
```bash
git commit -m "Initial commit: Proyecto de Métodos Numéricos con exportación a Excel"
```

## Para subir a GitHub:

### 5. Crear repositorio en GitHub (vía web)
- Ve a https://github.com/new
- Crea un nuevo repositorio (por ejemplo: "MetodosNumericos-Python")
- NO inicialices con README (ya lo tienes)

### 6. Conectar con GitHub
```bash
git remote add origin https://github.com/TU_USUARIO/TU_REPOSITORIO.git
git branch -M main
git push -u origin main
```

## Comandos útiles para el futuro:

```bash
# Ver estado de cambios
git status

# Agregar cambios
git add .

# Hacer commit
git commit -m "Descripción de cambios"

# Subir cambios
git push

# Ver historial
git log --oneline
```
