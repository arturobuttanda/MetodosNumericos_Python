"""
Utilidades para exportar datos a Excel.
"""

import os
import tempfile
import xlsxwriter
from typing import List, Any, Optional
from tkinter import filedialog, messagebox

def exportar_excel(
    data: List[List[Any]], 
    headers: List[str], 
    filename: Optional[str] = None,
    figura = None,
    sheet_name: str = "Resultados"
) -> bool:
    """
    Exporta datos y opcionalmente una gráfica a un archivo Excel.
    
    Args:
        data: Lista de listas con los datos (filas)
        headers: Lista con los encabezados de las columnas
        filename: Ruta del archivo (si es None, abre diálogo)
        figura: Objeto Figure de matplotlib (opcional)
        sheet_name: Nombre de la hoja de cálculo
        
    Returns:
        True si se exportó correctamente, False si hubo error o cancelación
    """
    try:
        # Si no se provee filename, abrir diálogo
        if not filename:
            filename = filedialog.asksaveasfilename(
                defaultextension=".xlsx",
                filetypes=[("Archivos de Excel", "*.xlsx"), ("Todos los archivos", "*.*")],
                title="Guardar resultados como"
            )
            
        if not filename:
            return False
            
        # Crear workbook y worksheet
        workbook = xlsxwriter.Workbook(filename)
        worksheet = workbook.add_worksheet(sheet_name)
        
        # Estilos
        header_format = workbook.add_format({
            'bold': True,
            'text_wrap': True,
            'valign': 'top',
            'fg_color': '#D7E4BC',
            'border': 1
        })
        
        cell_format = workbook.add_format({
            'border': 1
        })
        
        # Escribir encabezados
        for col_num, value in enumerate(headers):
            worksheet.write(0, col_num, value, header_format)
            
        # Escribir datos
        for row_num, row_data in enumerate(data, 1):
            for col_num, value in enumerate(row_data):
                worksheet.write(row_num, col_num, value, cell_format)
                
        # Ajustar ancho de columnas (simple)
        worksheet.set_column(0, len(headers) - 1, 15)
        
        # Insertar imagen si existe
        if figura:
            try:
                # Guardar imagen temporalmente
                with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as tmp_file:
                    tmp_path = tmp_file.name
                
                figura.savefig(tmp_path, format='png', dpi=100, bbox_inches='tight')
                
                # Insertar en Excel (dejando espacio después de la tabla)
                start_row = len(data) + 3
                worksheet.insert_image(start_row, 0, tmp_path, {'x_scale': 0.8, 'y_scale': 0.8})
                
                # Cerrar workbook antes de borrar el archivo temporal
                workbook.close()
                
                # Limpiar archivo temporal
                try:
                    os.remove(tmp_path)
                except:
                    pass
                    
                return True
                
            except Exception as e:
                print(f"Error al guardar imagen: {e}")
                # Si falla la imagen, intentar cerrar el workbook de todas formas
                try:
                    workbook.close()
                except:
                    pass
                return True # Retornamos True porque los datos sí se guardaron
        
        workbook.close()
        return True
        
    except Exception as e:
        messagebox.showerror("Error de Exportación", f"No se pudo exportar el archivo:\n{str(e)}")
        return False

def exportar_excel_completo(
    data: List[List[Any]], 
    headers: List[str],
    metadata: Optional[dict] = None,
    filename: Optional[str] = None,
    figura = None,
    sheet_name: str = "Resultados"
) -> bool:
    """
    Exporta datos con metadatos completos (parámetros, resultados, etc.) y gráfica a Excel.
    
    Args:
        data: Lista de listas con los datos tabulares (filas)
        headers: Lista con los encabezados de las columnas
        metadata: Diccionario con información adicional:
            - 'titulo_metodo': Nombre del método (str)
            - 'parametros': Dict con parámetros de entrada
            - 'resultados': Dict con resultados finales
        filename: Ruta del archivo (si es None, abre diálogo)
        figura: Objeto Figure de matplotlib (opcional)
        sheet_name: Nombre de la hoja de cálculo
        
    Returns:
        True si se exportó correctamente, False si hubo error o cancelación
    """
    try:
        # Si no se provee filename, abrir diálogo
        if not filename:
            filename = filedialog.asksaveasfilename(
                defaultextension=".xlsx",
                filetypes=[("Archivos de Excel", "*.xlsx"), ("Todos los archivos", "*.*")],
                title="Guardar resultados como"
            )
            
        if not filename:
            return False
            
        # Crear workbook y worksheet
        workbook = xlsxwriter.Workbook(filename)
        worksheet = workbook.add_worksheet(sheet_name)
        
        # Estilos
        title_format = workbook.add_format({
            'bold': True,
            'font_size': 14,
            'align': 'center',
            'valign': 'vcenter',
            'fg_color': '#4472C4',
            'font_color': 'white',
            'border': 1
        })
        
        section_format = workbook.add_format({
            'bold': True,
            'font_size': 12,
            'fg_color': '#D9E1F2',
            'border': 1
        })
        
        header_format = workbook.add_format({
            'bold': True,
            'text_wrap': True,
            'valign': 'top',
            'fg_color': '#D7E4BC',
            'border': 1
        })
        
        cell_format = workbook.add_format({
            'border': 1
        })
        
        label_format = workbook.add_format({
            'bold': True,
            'border': 1
        })
        
        current_row = 0
        
        # TÍTULO DEL MÉTODO
        if metadata and 'titulo_metodo' in metadata:
            worksheet.merge_range(current_row, 0, current_row, max(len(headers) - 1, 3), 
                                metadata['titulo_metodo'], title_format)
            current_row += 1
            worksheet.write(current_row, 0, "", cell_format)  # Fila vacía
            current_row += 1
        
        # PARÁMETROS DE ENTRADA
        if metadata and 'parametros' in metadata:
            worksheet.merge_range(current_row, 0, current_row, max(len(headers) - 1, 3),
                                "PARÁMETROS DE ENTRADA", section_format)
            current_row += 1
            
            for key, value in metadata['parametros'].items():
                worksheet.write(current_row, 0, f"{key}:", label_format)
                worksheet.write(current_row, 1, str(value), cell_format)
                current_row += 1
            
            worksheet.write(current_row, 0, "", cell_format)  # Fila vacía
            current_row += 1
        
        # TABLA DE DATOS PRINCIPALES
        if data and headers:
            worksheet.merge_range(current_row, 0, current_row, len(headers) - 1,
                                "TABLA DE ITERACIONES/CÁLCULOS", section_format)
            current_row += 1
            
            # Escribir encabezados
            for col_num, value in enumerate(headers):
                worksheet.write(current_row, col_num, value, header_format)
            current_row += 1
                
            # Escribir datos
            for row_data in data:
                for col_num, value in enumerate(row_data):
                    worksheet.write(current_row, col_num, value, cell_format)
                current_row += 1
            
            worksheet.write(current_row, 0, "", cell_format)  # Fila vacía
            current_row += 1
        
        # RESULTADOS FINALES
        if metadata and 'resultados' in metadata:
            worksheet.merge_range(current_row, 0, current_row, max(len(headers) - 1, 3),
                                "RESULTADOS FINALES", section_format)
            current_row += 1
            
            for key, value in metadata['resultados'].items():
                worksheet.write(current_row, 0, f"{key}:", label_format)
                worksheet.write(current_row, 1, str(value), cell_format)
                current_row += 1
            
            worksheet.write(current_row, 0, "", cell_format)  # Fila vacía
            current_row += 1
        
        # Ajustar ancho de columnas
        worksheet.set_column(0, 0, 25)  # Primera columna más ancha para labels
        worksheet.set_column(1, max(len(headers), 3), 15)
        
        # Insertar imagen si existe
        if figura:
            try:
                # Guardar imagen temporalmente
                with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as tmp_file:
                    tmp_path = tmp_file.name
                
                figura.savefig(tmp_path, format='png', dpi=100, bbox_inches='tight')
                
                # Insertar en Excel
                worksheet.insert_image(current_row, 0, tmp_path, {'x_scale': 0.8, 'y_scale': 0.8})
                
                # Cerrar workbook antes de borrar el archivo temporal
                workbook.close()
                
                # Limpiar archivo temporal
                try:
                    os.remove(tmp_path)
                except:
                    pass
                    
                return True
                
            except Exception as e:
                print(f"Error al guardar imagen: {e}")
                try:
                    workbook.close()
                except:
                    pass
                return True
        
        workbook.close()
        return True
        
    except Exception as e:
        messagebox.showerror("Error de Exportación", f"No se pudo exportar el archivo:\n{str(e)}")
        return False


def extraer_datos_treeview(treeview) -> List[List[Any]]:
    """Extrae todos los datos de un Treeview."""
    data = []
    for item in treeview.get_children():
        values = treeview.item(item)['values']
        data.append(list(values))
    return data

def obtener_headers_treeview(treeview) -> List[str]:
    """Obtiene los encabezados de un Treeview."""
    columns = treeview['columns']
    headers = []
    for col in columns:
        headers.append(treeview.heading(col)['text'])
    return headers
