import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from logic.strings_logic import get_prefixes, get_suffixes, get_substrings
from logic.languages_logic import get_kleene_closure, get_positive_closure
from logic.afd_logic import DFA

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Simulador y Constructor AFD - ESCOM")
        self.root.geometry("1400x950")
        self.root.configure(bg="#0f172a")
        
        # --- INICIALIZACIÓN DE VARIABLES (CRÍTICO) ---
        self.dfa_sim = DFA()
        self.dfa_const = DFA()
        self.celdas_const = {}
        self.c_in = {} 

        self.temas = {
            0: {"accent": "#10b981", "btn": "#059669"}, # Verde
            1: {"accent": "#fbbf24", "btn": "#d97706"}, # Amarillo
            2: {"accent": "#a855f7", "btn": "#7c3aed"}, # Morado
            3: {"accent": "#db2777", "btn": "#be185d"}  # Rosa
        }

        self.style = ttk.Style()
        self.style.theme_use('default')
        self.style.configure("TNotebook", background="#0f172a", borderwidth=0)
        self.style.configure("TNotebook.Tab", background="#1e293b", foreground="white", padding=[20, 8], font=("Arial", 10, "bold"))
        
        self.nb = ttk.Notebook(self.root)
        self.nb.pack(expand=True, fill="both", padx=15, pady=15)

        nombres = [" 1. CADENAS ", " 2. LENGUAJES ", " 3. SIMULADOR ", " 4. CONSTRUCTOR "]
        self.tabs = [tk.Frame(self.nb, bg="#1e293b") for _ in range(4)]
        for tab, nom in zip(self.tabs, nombres): 
            self.nb.add(tab, text=nom)

        self.nb.bind("<<NotebookTabChanged>>", self.actualizar_estilo_pestaña)

        self.setup_tab_cadenas()
        self.setup_tab_lenguajes()
        self.setup_tab_simulador()
        self.setup_tab_constructor()

    def actualizar_estilo_pestaña(self, event):
        idx = self.nb.index("current")
        color_accent = self.temas[idx]["accent"]
        self.style.map("TNotebook.Tab", background=[("selected", color_accent)], foreground=[("selected", "black")])

    def obtener_recorrido_str(self, dfa_obj, cadena):
        curr = dfa_obj.initial_state
        if not curr: return "Error: No se ha definido un estado inicial.", False
        pasos = [f"INICIO: {curr}"]
        for char in cadena:
            next_state = dfa_obj.transitions.get((curr, char))
            if next_state:
                pasos.append(f"Estado {curr} --({char})--> {next_state}")
                curr = next_state
            else:
                pasos.append(f"BLOQUEO: No existe transición desde {curr} con '{char}'")
                return "\n".join(pasos), False
        es_final = curr in dfa_obj.final_states
        pasos.append(f"\nFINAL: {curr} ({'ACEPTADO' if es_final else 'NO ACEPTADO'})")
        return "\n".join(pasos), es_final

    # --- PESTAÑA 1: CADENAS ---
    def setup_tab_cadenas(self):
        t = self.temas[0]; main_f = tk.Frame(self.tabs[0], bg="#1e293b")
        main_f.pack(fill="both", expand=True, padx=20, pady=20)
        left_p = tk.Frame(main_f, bg="#1e293b", width=350); left_p.pack(side="left", fill="y", padx=(0, 20)); left_p.pack_propagate(False)
        tk.Label(left_p, text="CADENA w:", bg="#1e293b", fg="white").pack(anchor="w")
        self.ent_w = tk.Entry(left_p, font=("Consolas", 13), bg="#0f172a", fg="white", relief="flat"); self.ent_w.pack(fill="x", pady=10)
        tk.Button(left_p, text="ANALIZAR", command=self.run_c, bg=t["btn"], fg="white", font=("bold", 10), pady=10).pack(fill="x")
        right_p = tk.Frame(main_f, bg="#1e293b"); right_p.pack(side="right", fill="both", expand=True)
        self.txt_c = tk.Text(right_p, bg="#020617", fg=t["accent"], font=("Consolas", 12), padx=15, pady=15); self.txt_c.pack(fill="both", expand=True)

    def run_c(self):
        w = self.ent_w.get()
        res = f"PREFIJOS: {get_prefixes(w)}\n\nSUFIJOS: {get_suffixes(w)}\n\nSUBCADENAS: {get_substrings(w)}"
        self.txt_c.delete("1.0", tk.END); self.txt_c.insert(tk.END, res)

    # --- PESTAÑA 2: LENGUAJES ---
    def setup_tab_lenguajes(self):
        t = self.temas[1]; main_f = tk.Frame(self.tabs[1], bg="#1e293b")
        main_f.pack(fill="both", expand=True, padx=20, pady=20)
        left_p = tk.Frame(main_f, bg="#1e293b", width=350); left_p.pack(side="left", fill="y", padx=(0, 20)); left_p.pack_propagate(False)
        tk.Label(left_p, text="ALFABETO Σ:", bg="#1e293b", fg="white").pack(anchor="w")
        self.ent_l = tk.Entry(left_p, font=("Consolas", 13), bg="#0f172a", fg="white", relief="flat"); self.ent_l.pack(fill="x", pady=5)
        tk.Label(left_p, text="LONGITUD MÁXIMA (n):", bg="#1e293b", fg="white").pack(anchor="w", pady=(10,0))
        self.ent_n = tk.Entry(left_p, font=("Consolas", 13), bg="#0f172a", fg="white", relief="flat"); self.ent_n.insert(0, "3"); self.ent_n.pack(fill="x", pady=5)
        tk.Button(left_p, text="GENERAR", command=self.run_l, bg=t["btn"], fg="black", font=("bold", 10), pady=10).pack(fill="x", pady=20)
        right_p = tk.Frame(main_f, bg="#1e293b"); right_p.pack(side="right", fill="both", expand=True)
        self.txt_l = tk.Text(right_p, bg="#020617", fg=t["accent"], font=("Consolas", 12), padx=15, pady=15); self.txt_l.pack(fill="both", expand=True)

    def run_l(self):
        sig = [x.strip() for x in self.ent_l.get().split(",") if x.strip()]
        try: n_val = int(self.ent_n.get().strip())
        except: messagebox.showerror("Error", "n debe ser entero"); return
        res = f"SIGMA* (n={n_val}): {get_kleene_closure(sig, n_val)}\n\nSIGMA+ (n={n_val}): {get_positive_closure(sig, n_val)}"
        self.txt_l.delete("1.0", tk.END); self.txt_l.insert(tk.END, res)

    # --- PESTAÑA 3: SIMULADOR ---
    def setup_tab_simulador(self):
        t = self.temas[2]; top = tk.Frame(self.tabs[2], bg="#0f172a"); top.pack(fill="x")
        tk.Button(top, text="CARGAR ARCHIVO", command=self.importar_sim, bg=t["btn"], fg="white", font=("bold", 10), padx=15).pack(side="left", padx=20, pady=10)
        self.lbl_q = tk.Label(top, text="M = (Q, Σ, δ, q0, F)", bg="#0f172a", fg=t["accent"], font=("Consolas", 12, "bold")); self.lbl_q.pack(side="right", padx=20)
        paned = tk.PanedWindow(self.tabs[2], orient="horizontal", bg="#1e293b", borderwidth=0); paned.pack(fill="both", expand=True)
        self.can_sim = tk.Canvas(paned, bg="#020617", highlightthickness=1, highlightbackground=t["accent"]); paned.add(self.can_sim, stretch="always", width=800)
        self.f_tabla_sim = tk.Frame(paned, bg="#1e293b", width=400); paned.add(self.f_tabla_sim, stretch="never")
        bottom = tk.Frame(self.tabs[2], bg="#0f172a", pady=15); bottom.pack(fill="x")
        val_f = tk.Frame(bottom, bg="#0f172a"); val_f.pack(side="left", padx=20, anchor="n")
        self.ent_cad_sim = tk.Entry(val_f, font=("Consolas", 14), width=35, bg="#1e293b", fg="white", relief="flat"); self.ent_cad_sim.pack(pady=10)
        tk.Button(val_f, text="VALIDAR EN AFD", command=self.validar_sim, bg=t["btn"], fg="white", font=("bold", 11), pady=5).pack(fill="x")
        self.lbl_res_sim = tk.Label(val_f, text="ESTADO: ---", bg="#0f172a", fg="white", font=("Arial", 14, "bold")); self.lbl_res_sim.pack(pady=20)
        self.txt_trace_sim = tk.Text(bottom, height=10, bg="#020617", fg=t["accent"], font=("Consolas", 12), relief="flat", padx=15, pady=10); self.txt_trace_sim.pack(side="right", padx=20, fill="both", expand=True)

    def importar_sim(self):
        p = filedialog.askopenfilename()
        if p:
            if p.endswith(".json"): self.dfa_sim.load_from_json(p)
            else: self.dfa_sim.load_from_jff(p)
            self.root.update(); self.dfa_sim.draw_on_canvas(self.can_sim)
            self.mostrar_tabla(self.f_tabla_sim, self.dfa_sim, color_accent=self.temas[2]["accent"])
            self.update_q_ui()

    def validar_sim(self):
        rec, ok = self.obtener_recorrido_str(self.dfa_sim, self.ent_cad_sim.get())
        self.txt_trace_sim.delete("1.0", tk.END); self.txt_trace_sim.insert(tk.END, rec)
        self.lbl_res_sim.config(text="ACEPTADA" if ok else "RECHAZADA", fg="#10b981" if ok else "#ef4444")

    def update_q_ui(self):
        d = self.dfa_sim
        e_str = ",".join(str(s) for s in d.states if s is not None)
        a_str = ",".join(str(a) for a in d.alphabet if a is not None)
        f_str = ",".join(str(f) for f in d.final_states if f is not None)
        ini = d.initial_state if d.initial_state is not None else "q?"
        self.lbl_q.config(text=f"M = ({{{e_str}}}, {{{a_str}}}, δ, {ini}, {{{f_str}}})")

    # --- PESTAÑA 4: CONSTRUCTOR ---
    def setup_tab_constructor(self):
        t = self.temas[3]; main_f = tk.Frame(self.tabs[3], bg="#1e293b")
        main_f.pack(fill="both", expand=True, padx=10, pady=10)
        
        p_left = tk.Frame(main_f, bg="#1e293b", width=300); p_left.pack(side="left", fill="y", padx=(0, 10)); p_left.pack_propagate(False)
        for txt, key in [("Estados Q:", "q"), ("Alfabeto Σ:", "s"), ("Inicial q0:", "i"), ("Finales F:", "f")]:
            tk.Label(p_left, text=txt, bg="#1e293b", fg=t["accent"], font=("bold", 9)).pack(anchor="w")
            e = tk.Entry(p_left, bg="#0f172a", fg="white", insertbackground="white", relief="flat"); e.pack(fill="x", pady=2); self.c_in[key] = e
        
        tk.Button(p_left, text="GENERAR TABLA δ", command=self.gen_matriz_c, bg=t["btn"], fg="white", font=("bold", 9), pady=8).pack(fill="x", pady=10)
        f_save = tk.Frame(p_left, bg="#1e293b"); f_save.pack(fill="x", pady=5)
        tk.Button(f_save, text="GUARDAR JSON", command=self.exportar_json_c, bg=t["btn"], fg="white", font=("bold", 8)).pack(side="left", fill="x", expand=True, padx=(0, 2))
        tk.Button(f_save, text="GUARDAR JFF", command=self.exportar_jff_c, bg=t["btn"], fg="white", font=("bold", 8)).pack(side="left", fill="x", expand=True, padx=(2, 0))
        self.f_m_c = tk.Frame(p_left, bg="#0f172a"); self.f_m_c.pack(fill="both", expand=True, pady=10)

        p_right = tk.Frame(main_f, bg="#1e293b"); p_right.pack(side="right", fill="both", expand=True)
        self.can_c = tk.Canvas(p_right, bg="#020617", height=400, highlightthickness=1, highlightbackground=t["accent"]); self.can_c.pack(fill="x", padx=5)
        
        bottom_c = tk.Frame(p_right, bg="#1e293b", pady=15); bottom_c.pack(fill="both", expand=True)
        val_f_c = tk.Frame(bottom_c, bg="#1e293b"); val_f_c.pack(side="left", padx=10, anchor="n")
        tk.Label(val_f_c, text="CADENA A PROBAR:", bg="#1e293b", fg="white", font=("bold", 10)).pack(anchor="w")
        self.ent_val_c = tk.Entry(val_f_c, font=("Consolas", 14), width=25, bg="#0f172a", fg="white", relief="flat"); self.ent_val_c.pack(pady=10)
        tk.Button(val_f_c, text="DIBUJAR Y VALIDAR", command=self.upd_and_test_c, bg=t["btn"], fg="white", font=("bold", 10), pady=5).pack(fill="x")
        self.lbl_res_c = tk.Label(val_f_c, text="ESTADO: ---", bg="#1e293b", fg="white", font=("Arial", 14, "bold")); self.lbl_res_c.pack(pady=20)
        
        self.txt_trace_c = tk.Text(bottom_c, height=10, bg="#020617", fg=t["accent"], font=("Consolas", 11), relief="flat", padx=10, pady=10)
        self.txt_trace_c.pack(side="right", padx=10, fill="both", expand=True)

    def gen_matriz_c(self):
        self.dfa_const.states = [x.strip() for x in self.c_in['q'].get().split(",") if x.strip()]
        self.dfa_const.alphabet = [x.strip() for x in self.c_in['s'].get().split(",") if x.strip()]
        self.celdas_const = self.mostrar_tabla(self.f_m_c, self.dfa_const, editable=True, color_accent=self.temas[3]["accent"])

    def sync_dfa_const(self):
        self.dfa_const.states = [x.strip() for x in self.c_in['q'].get().split(",") if x.strip()]
        self.dfa_const.alphabet = [x.strip() for x in self.c_in['s'].get().split(",") if x.strip()]
        self.dfa_const.initial_state = self.c_in['i'].get().strip()
        self.dfa_const.final_states = [x.strip() for x in self.c_in['f'].get().split(",") if x.strip()]
        self.dfa_const.transitions = {}
        for (q, a), ent in self.celdas_const.items():
            dest = ent.get().strip(); 
            if dest: self.dfa_const.transitions[(q, a)] = dest

    def upd_and_test_c(self):
        self.sync_dfa_const(); self.root.update(); self.dfa_const.draw_on_canvas(self.can_c)
        rec, ok = self.obtener_recorrido_str(self.dfa_const, self.ent_val_c.get())
        self.txt_trace_c.delete("1.0", tk.END); self.txt_trace_c.insert(tk.END, rec)
        self.lbl_res_c.config(text="ACEPTADA" if ok else "RECHAZADA", fg="#10b981" if ok else "#ef4444")

    def exportar_json_c(self):
        self.sync_dfa_const(); p = filedialog.asksaveasfilename(defaultextension=".json")
        if p: self.dfa_const.save_to_json(p); messagebox.showinfo("Éxito", "Guardado JSON.")

    def exportar_jff_c(self):
        self.sync_dfa_const(); p = filedialog.asksaveasfilename(defaultextension=".jff")
        if p: self.dfa_const.save_to_jff(p); messagebox.showinfo("Éxito", "Guardado JFF.")

    def mostrar_tabla(self, frame, dfa_obj, editable=False, color_accent="#38bdf8"):
        for w in frame.winfo_children(): w.destroy()
        h_bg = "#334155"; c_w = 10
        tk.Label(frame, text="δ", bg=h_bg, fg=color_accent, width=c_w, font=("bold", 10)).grid(row=0, column=0, sticky="nsew", padx=1, pady=1)
        for j, a in enumerate(dfa_obj.alphabet):
            tk.Label(frame, text=a, bg=h_bg, fg=color_accent, width=c_w, font=("bold", 10)).grid(row=0, column=j+1, sticky="nsew", padx=1, pady=1)
        dict_r = {}
        for i, q in enumerate(dfa_obj.states):
            r_bg = "#1e293b" if i % 2 == 0 else "#0f172a"
            tk.Label(frame, text=q, bg=h_bg, fg="white", width=c_w, font=("bold", 10)).grid(row=i+1, column=0, sticky="nsew", padx=1, pady=1)
            for j, a in enumerate(dfa_obj.alphabet):
                v = dfa_obj.transitions.get((q, a), "")
                if editable:
                    e = tk.Entry(frame, width=c_w, justify="center", bg="#1e293b", fg="white", relief="flat", insertbackground="white")
                    e.insert(0, v); e.grid(row=i+1, column=j+1, sticky="nsew", padx=1, pady=1); dict_r[(q, a)] = e
                else:
                    tk.Label(frame, text=v if v else "-", bg=r_bg, fg="white", width=c_w).grid(row=i+1, column=j+1, sticky="nsew", padx=1, pady=1)
        return dict_r

if __name__ == "__main__":
    root = tk.Tk(); app = App(root); root.mainloop()