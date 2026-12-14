# Calculadora de Impresión 3D (v0.0.0)

**By: ERICK YESID CARREÑO SÁNCHEZ**

Aplicación minimalista desarrollada en **Python + Flet** para calcular de forma rápida el costo base (filamento y energía eléctrica) de piezas impresas en 3D.

![Boceto de interfaz](boceto_ui.png)

## Características
- **Datos de la pieza:** peso estimado en gramos (`g`) y tiempo estimado en horas (`h`).
- **Parámetros de costo configurables:** precio del rollo de 1 kg, consumo eléctrico de la impresora en Watts (`W`) y tarifa de energía (`kWh`).
- **Cálculo directo:** obtiene al instante el costo de filamento, costo de energía y costo total base, iniciando todos los campos en `0` para que cada usuario ingrese sus propios valores.

## Instalación y ejecución

1. Clona o descarga este repositorio:
   ```bash
   git clone https://github.com/erickyesid2/cotizador-3d.git
   cd cotizador-3d
   ```

2. Instala las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

3. Ejecuta la aplicación:
   ```bash
   python main.py
   ```

## Autoría y Licencia
Desarrollado por **ERICK YESID CARREÑO SÁNCHEZ** (`By: ERICK YESID CARREÑO SÁNCHEZ`).  
Distribuido bajo la licencia **MIT**. Consulta el archivo `LICENSE` para más información.
