import tkinter as tk
import unittest

class CalculatorApp(tk.Tk):
    """Aplikacja kalkulatora z walidacją danych."""
    
    def __init__(self):
        super().__init__()
        self.title("Kalkulator Sumy")
        self.geometry("300x200")
        
        self.label1 = tk.Label(self, text="Pierwsza liczba:")
        self.label1.pack(pady=5)
        self.entry1 = tk.Entry(self)
        self.entry1.pack(pady=5)
        
        self.label2 = tk.Label(self, text="Druga liczba:")
        self.label2.pack(pady=5)
        self.entry2 = tk.Entry(self)
        self.entry2.pack(pady=5)
        
        self.btn_calc = tk.Button(self, text="Oblicz", command=self.calculate)
        self.btn_calc.pack(pady=10)
        
        self.btn_clear = tk.Button(self, text="Wyczyść", command=self.clear)
        self.btn_clear.pack(pady=5)
        
        self.result_label = tk.Label(self, text="Wynik: -", fg="blue")
        self.result_label.pack(pady=10)
    
    def calculate(self):
        """Oblicza sumę dwóch liczb z walidacją."""
        try:
            num1 = float(self.entry1.get())
            num2 = float(self.entry2.get())
            result = num1 + num2
            if result == int(result):
                self.result_label.config(text=f"Wynik: {int(result)}")
            else:
                self.result_label.config(text=f"Wynik: {result}")
        except ValueError:
            self.result_label.config(text="Błąd danych", fg="red")
    
    def clear(self):
        """Czyści pola Entry i Label (Ćwiczenie 1)."""
        self.entry1.delete(0, tk.END)
        self.entry2.delete(0, tk.END)
        self.result_label.config(text="Wynik: -", fg="blue")


class TestCalculatorApp(unittest.TestCase):
    """Testy jednostkowe dla kalkulatora."""
    
    def setUp(self):
        """Inicjalizacja aplikacji przed każdym testem."""
        self.app = CalculatorApp()
        self.app.withdraw()
    
    def tearDown(self):
        """Czyszczenie po każdym teście."""
        self.app.destroy()
    
    def test_sum_positive_numbers(self):
        """Test 1: Czy 5 + 10 daje 15."""
        self.app.entry1.insert(0, "5")
        self.app.entry2.insert(0, "10")
        self.app.btn_calc.invoke()
        self.app.update()
        
        result = self.app.result_label.cget("text")
        self.assertEqual(result, "Wynik: 15")
    
    def test_invalid_first_input(self):
        """Test 2: Czy wpisanie 'abc' i '5' skutkuje 'Błąd danych'."""
        self.app.entry1.insert(0, "abc")
        self.app.entry2.insert(0, "5")
        self.app.btn_calc.invoke()
        self.app.update()
        
        result = self.app.result_label.cget("text")
        self.assertEqual(result, "Błąd danych")
    
    def test_empty_input(self):
        """Test 3: Czy puste pola dają 'Błąd danych'."""
        self.app.btn_calc.invoke()
        self.app.update()
        
        result = self.app.result_label.cget("text")
        self.assertEqual(result, "Błąd danych")
    
    def test_clear_button(self):
        """Ćwiczenie 1: Test przycisku Wyczyść."""
        self.app.entry1.insert(0, "10")
        self.app.entry2.insert(0, "20")
        self.app.result_label.config(text="Wynik: 30")
        
        self.app.btn_clear.invoke()
        self.app.update()
        
        self.assertEqual(self.app.entry1.get(), "")
        self.assertEqual(self.app.entry2.get(), "")
        self.assertEqual(self.app.result_label.cget("text"), "Wynik: -")
    
    def test_button_visibility(self):
        """Ćwiczenie 2: Test widoczności widżetów."""
        self.app.deiconify()
        self.app.update()
        
        self.assertTrue(self.app.btn_calc.winfo_ismapped())


if __name__ == "__main__":
    unittest.main()