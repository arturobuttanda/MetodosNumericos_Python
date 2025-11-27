import sys
import os
import unittest
from unittest.mock import MagicMock, patch

# Add project root to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

class TestExportFeature(unittest.TestCase):
    def setUp(self):
        # Mock tkinter and matplotlib to avoid GUI issues during test
        self.mock_tk = MagicMock()
        sys.modules['tkinter'] = self.mock_tk
        sys.modules['tkinter.ttk'] = MagicMock()
        sys.modules['matplotlib'] = MagicMock()
        sys.modules['matplotlib.pyplot'] = MagicMock()
        sys.modules['matplotlib.figure'] = MagicMock()
        sys.modules['matplotlib.backends.backend_tkagg'] = MagicMock()

    def test_xlsxwriter_installed(self):
        try:
            import xlsxwriter
            print("xlsxwriter is installed.")
        except ImportError:
            self.fail("xlsxwriter is not installed.")

    def test_export_utils_exists(self):
        try:
            from backend import export_utils
            self.assertTrue(hasattr(export_utils, 'exportar_excel'))
            print("backend.export_utils exists and has exportar_excel.")
        except ImportError:
            self.fail("backend.export_utils could not be imported.")

    def test_forms_have_export_method(self):
        # List of forms to check
        forms_to_check = [
            'gui.integracion.frm_cuadratura_adaptativa',
            'gui.integracion.frm_romberg',
            'gui.integracion.frm_cuadratura_gaussiana',
            'gui.ecuaciones.frm_biseccion',
            'gui.ecuaciones.frm_falsa_posicion',
            'gui.ecuaciones.frm_newton_raphson',
            'gui.ecuaciones.frm_secante',
            'gui.ecuaciones.frm_punto_fijo',
            'gui.ecuaciones.frm_muller',
            'gui.interpolacion.frm_diferencias_divididas',
            'gui.interpolacion.frm_newton_diferencias_finitas',
            'gui.interpolacion.frm_neville'
        ]

        for form_module in forms_to_check:
            try:
                import inspect
                module = __import__(form_module, fromlist=['*'])
                
                # Find the class in the module
                class_name = None
                for name, obj in vars(module).items():
                    if inspect.isclass(obj) and name.startswith('Formulario'):
                        class_name = name
                        break
                
                if class_name:
                    cls = getattr(module, class_name)
                    self.assertTrue(hasattr(cls, 'exportar'), f"{class_name} in {form_module} does not have 'exportar' method.")
                    print(f"{class_name} has exportar method.")
                else:
                    print(f"Warning: Could not find Formulario class in {form_module}. Available: {dir(module)}")

            except ImportError as e:
                self.fail(f"Could not import {form_module}: {e}")
            except Exception as e:
                self.fail(f"Error checking {form_module}: {e}")

if __name__ == '__main__':
    unittest.main()
