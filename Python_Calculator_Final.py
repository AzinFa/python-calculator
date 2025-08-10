
from math import pi, sqrt
import tkinter as tk
from tkinter import ttk, messagebox

APP_TITLE = "Integer calculations and volume and lateral area"

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(APP_TITLE)
        self.geometry("1200x700")
        self.configure(bg="#ff00ff")  # magenta background
        
        container = tk.Frame(self, bg="white")
        container.pack(fill="both", expand=True, padx=16, pady=16)
        
        # Title
        title = tk.Label(
            container, text=APP_TITLE, font=("Times New Roman", 24, "bold"),
            bg="#ffc9d0", fg="white"
        )
        title.pack(fill="x", pady=(0, 16))
        
        body = tk.Frame(container, bg="white")
        body.pack(fill="both", expand=True)
        
        # Left and Right frames
        left = tk.LabelFrame(body, text="Integer Calculator", font=("Times New Roman", 14, "bold"), bg="white")
        left.pack(side="left", fill="both", expand=True, padx=(0, 8), pady=8)
        
        right = tk.LabelFrame(body, text="Solids", font=("Times New Roman", 14, "bold"), bg="white")
        right.pack(side="right", fill="both", expand=True, padx=(8, 0), pady=8)
        
        self.build_left(left)
        self.build_right(right)
    
    # ---------- Left panel: Integer calculator ----------
    def build_left(self, parent):
        # Variables
        self.first_var = tk.StringVar()
        self.second_var = tk.StringVar()
        self.result_var = tk.StringVar()
        self.op_var = tk.StringVar(value="sum")
        
        # Input 1
        tk.Label(parent, text="Input 1", font=("Times New Roman", 12, "bold"), bg="white").grid(row=0, column=0, sticky="w", padx=10, pady=(10, 5))
        e1 = tk.Entry(parent, textvariable=self.first_var, font=("Times New Roman", 12))
        e1.grid(row=0, column=1, padx=10, pady=(10, 5))
        
        # Input 2
        tk.Label(parent, text="Input 2", font=("Times New Roman", 12, "bold"), bg="white").grid(row=1, column=0, sticky="w", padx=10, pady=5)
        e2 = tk.Entry(parent, textvariable=self.second_var, font=("Times New Roman", 12))
        e2.grid(row=1, column=1, padx=10, pady=5)
        
        # Operation
        tk.Label(parent, text="Operation:", font=("Times New Roman", 12, "bold"), bg="white").grid(row=2, column=0, sticky="w", padx=10, pady=5)
        cb = ttk.Combobox(parent, textvariable=self.op_var, state="readonly", values=["sum", "subtraction", "multiplication", "divide"])
        cb.grid(row=2, column=1, padx=10, pady=5, sticky="ew")
        
        # Answer
        tk.Label(parent, text="Answer", font=("Times New Roman", 12, "bold"), bg="white").grid(row=3, column=0, sticky="w", padx=10, pady=5)
        res = tk.Entry(parent, textvariable=self.result_var, font=("Times New Roman", 12), state="readonly")
        res.grid(row=3, column=1, padx=10, pady=5)
        
        # Button
        calc_btn = tk.Button(parent, text="Calculate", font=("Times New Roman", 12, "bold"), command=self.calculate_operation)
        calc_btn.grid(row=4, column=0, columnspan=2, pady=12)
        
        parent.grid_columnconfigure(1, weight=1)

    
    def calculate_operation(self):
        # Validate numbers
        try:
            n1 = int(self.first_var.get().strip())
        except ValueError:
            messagebox.showerror("خطا", "Please enter a valid integer for the first number.")
            return
        try:
            n2 = int(self.second_var.get().strip())
        except ValueError:
            messagebox.showerror("خطا", "Please enter a valid integer for the second number.")
            return
        
        op = self.op_var.get()
        if op == "sum":
            result = n1 + n2
        elif op == "subtraction":
            result = n1 - n2
        elif op == "multiplication":
            result = n1 * n2
        elif op == "divide":
            if n2 == 0:
                messagebox.showerror("خطا", "Cannot divide by zero.")
                return
            result = n1 / n2
        else:
            messagebox.showerror("خطا", "Unknown operation.")
            return
        
        self.result_var.set(str(result))
    
    # ---------- Right panel: solids ----------
    def build_right(self, parent):
        nb = ttk.Notebook(parent)
        nb.pack(fill="both", expand=True, padx=8, pady=8)
        
        # Tabs
        cube_tab = tk.Frame(nb, bg="white")
        rect_tab = tk.Frame(nb, bg="white")
        cyl_tab = tk.Frame(nb, bg="white")
        cone_tab = tk.Frame(nb, bg="white")
        
        nb.add(cube_tab, text="Cube")
        nb.add(rect_tab, text="Rectangular")
        nb.add(cyl_tab, text="Cylinder")
        nb.add(cone_tab, text="Cone")
        
        self.init_cube(cube_tab)
        self.init_rect(rect_tab)
        self.init_cylinder(cyl_tab)
        self.init_cone(cone_tab)
    
    # Helpers to create labeled entry + readonly result
    def _labeled_entry(self, parent, row, label, var):
        tk.Label(parent, text=label, font=("Times New Roman", 12, "bold"), bg="white").grid(row=row, column=0, sticky="w", padx=10, pady=5)
        e = tk.Entry(parent, textvariable=var, font=("Times New Roman", 12))
        e.grid(row=row, column=1, padx=10, pady=5, sticky="ew")
        parent.grid_columnconfigure(1, weight=1)
        return e
    
    def _results_block(self, parent, row, vol_var, lat_var):
        tk.Label(parent, text="Volume:", font=("Times New Roman", 12, "bold"), bg="white").grid(row=row, column=0, sticky="w", padx=10, pady=(10,5))
        tk.Entry(parent, textvariable=vol_var, state="readonly", font=("Times New Roman", 12)).grid(row=row, column=1, padx=10, pady=(10,5), sticky="ew")
        tk.Label(parent, text="Lateral area:", font=("Times New Roman", 12, "bold"), bg="white").grid(row=row+1, column=0, sticky="w", padx=10, pady=5)
        tk.Entry(parent, textvariable=lat_var, state="readonly", font=("Times New Roman", 12)).grid(row=row+1, column=1, padx=10, pady=5, sticky="ew")
    
    # Cube
    def init_cube(self, tab):
        self.cube_side = tk.StringVar()
        self.cube_vol = tk.StringVar()
        self.cube_lat = tk.StringVar()
        
        self._labeled_entry(tab, 0, "Side (s):", self.cube_side)
        tk.Button(tab, text="Calculate", command=self.calc_cube, font=("Times New Roman", 12, "bold")).grid(row=1, column=0, columnspan=2, pady=8)
        self._results_block(tab, 2, self.cube_vol, self.cube_lat)
    
    def calc_cube(self):
        try:
            s = float(self.cube_side.get().strip())
        except ValueError:
            messagebox.showerror("خطا", "Enter a valid number for side.")
            return
        vol = s**3
        lat = 4 * s**2  # lateral area (four sides)
        self.cube_vol.set(f"{vol}")
        self.cube_lat.set(f"{lat}")
    
    # Rectangular Prism
    def init_rect(self, tab):
        self.rect_l = tk.StringVar()
        self.rect_w = tk.StringVar()
        self.rect_h = tk.StringVar()
        self.rect_vol = tk.StringVar()
        self.rect_lat = tk.StringVar()
        
        self._labeled_entry(tab, 0, "Length (l):", self.rect_l)
        self._labeled_entry(tab, 1, "Width (w):", self.rect_w)
        self._labeled_entry(tab, 2, "Height (h):", self.rect_h)
        tk.Button(tab, text="Calculate", command=self.calc_rect, font=("Times New Roman", 12, "bold")).grid(row=3, column=0, columnspan=2, pady=8)
        self._results_block(tab, 4, self.rect_vol, self.rect_lat)
    
    def calc_rect(self):
        try:
            l = float(self.rect_l.get().strip())
            w = float(self.rect_w.get().strip())
            h = float(self.rect_h.get().strip())
        except ValueError:
            messagebox.showerror("خطا", "Enter valid numbers for l, w, h.")
            return
        vol = l * w * h
        lat = 2 * h * (l + w)  # lateral surface area
        self.rect_vol.set(f"{vol}")
        self.rect_lat.set(f"{lat}")
    
    # Cylinder
    def init_cylinder(self, tab):
        self.cyl_r = tk.StringVar()
        self.cyl_h = tk.StringVar()
        self.cyl_vol = tk.StringVar()
        self.cyl_lat = tk.StringVar()
        
        self._labeled_entry(tab, 0, "Radius (r):", self.cyl_r)
        self._labeled_entry(tab, 1, "Height (h):", self.cyl_h)
        tk.Button(tab, text="Calculate", command=self.calc_cylinder, font=("Times New Roman", 12, "bold")).grid(row=2, column=0, columnspan=2, pady=8)
        self._results_block(tab, 3, self.cyl_vol, self.cyl_lat)
    
    def calc_cylinder(self):
        try:
            r = float(self.cyl_r.get().strip())
            h = float(self.cyl_h.get().strip())
        except ValueError:
            messagebox.showerror("خطا", "Enter valid numbers for r and h.")
            return
        vol = pi * r**2 * h
        lat = 2 * pi * r * h
        self.cyl_vol.set(f"{vol}")
        self.cyl_lat.set(f"{lat}")
    
    # Cone
    def init_cone(self, tab):
        self.cone_r = tk.StringVar()
        self.cone_h = tk.StringVar()
        self.cone_vol = tk.StringVar()
        self.cone_lat = tk.StringVar()
        
        self._labeled_entry(tab, 0, "Radius (r):", self.cone_r)
        self._labeled_entry(tab, 1, "Height (h):", self.cone_h)
        tk.Button(tab, text="Calculate", command=self.calc_cone, font=("Times New Roman", 12, "bold")).grid(row=2, column=0, columnspan=2, pady=8)
        self._results_block(tab, 3, self.cone_vol, self.cone_lat)
    
    def calc_cone(self):
        try:
            r = float(self.cone_r.get().strip())
            h = float(self.cone_h.get().strip())
        except ValueError:
            messagebox.showerror("خطا", "Enter valid numbers for r and h.")
            return
        l = sqrt(r**2 + h**2)  # slant height
        vol = (pi * r**2 * h) / 3
        lat = pi * r * l
        self.cone_vol.set(f"{vol}")
        self.cone_lat.set(f"{lat}")

if __name__ == "__main__":
    app = App()
    app.mainloop()
