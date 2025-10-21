import pandas as pd
import matplotlib.pyplot as plt


datos = {
    'Producto': ['Televisor', 'Celular', 'Laptop', 'Tablet', 'Audífonos'],
    'Ventas': [150, 200, 250, 300, 100],
    'Precio': [750, 650, 900, 400, 120]
}

df = pd.DataFrame(datos)


df['Precio'] = df['Precio'].apply(lambda x: f"${x:,.2f}")


html_tabla = df.to_html(index=False)


estadisticas = pd.DataFrame({
    'Métrica': [
        'Total de Productos',
        'Ventas Promedio',
        'Ventas Mínimas',
        'Ventas Máximas',
        'Desviación Estándar de Ventas',
        'Precio Promedio',
        'Precio Mínimo',
        'Precio Máximo',
        'Desviación Estándar de Precio'
    ],
    'Ventas': [
        len(df),
        df['Ventas'].mean(),
        df['Ventas'].min(),
        df['Ventas'].max(),
        df['Ventas'].std(),
        None,
        None,
        None,
        None
    ],
    'Precio': [
        len(df),
        f"${df['Precio'].str.replace('$', '').astype(float).mean():,.2f}",
        f"${df['Precio'].str.replace('$', '').astype(float).min():,.2f}",
        f"${df['Precio'].str.replace('$', '').astype(float).max():,.2f}",
        f"${df['Precio'].str.replace('$', '').astype(float).std():,.2f}",
        f"${df['Precio'].str.replace('$', '').astype(float).mean():,.2f}",
        f"${df['Precio'].str.replace('$', '').astype(float).min():,.2f}",
        f"${df['Precio'].str.replace('$', '').astype(float).max():,.2f}",
        f"${df['Precio'].str.replace('$', '').astype(float).std():,.2f}"
    ]
}).fillna('-').to_html(index=False)


plt.figure(figsize=(10, 6))
plt.bar(df['Producto'], df['Ventas'], color='skyblue')
plt.title('Ventas por Producto', fontsize=16)
plt.xlabel('Producto', fontsize=14)
plt.ylabel('Ventas', fontsize=14)
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("grafica_ventas.png")
plt.close()


css = """
/* estilos.css */
body {
    font-family: Arial, sans-serif;
    margin: 20px;
    background-color: #f4f4f4;
}

h1, h2 {
    color: #333;
}

table {
    width: 100%;
    border-collapse: collapse;
    margin-bottom: 20px;
    background-color: #fff;
}

th, td {
    padding: 10px;
    text-align: left;
    border: 1px solid #ddd;
}

th {
    background-color: #007BFF;
    color: white;
}

img {
    max-width: 100%;
    height: auto;
    display: block;
    margin: 0 auto;
}
"""

with open("estilos.css", "w", encoding="utf-8") as f:
    f.write(css)


html = f"""
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Datos de Ventas</title>
    <link rel="stylesheet" href="estilos.css">
</head>
<body>
    <h1>Datos de Ventas</h1>
    <h2>Tabla de Datos:</h2>
    {html_tabla}
    <h2>Estadísticas Descriptivas:</h2>
    {estadisticas}
    <h2>Gráfica de Ventas:</h2>
    <img src="grafica_ventas.png" alt="Gráfica de Ventas">
</body>
</html>
"""

with open("tabla.html", "w", encoding="utf-8") as f:
    f.write(html)

print("Archivos 'tabla.html' y 'estilos.css' creados")
