import tkinter as tk
from tkinter import messagebox, ttk, filedialog
import configparser
import os
from reportlab.lib.pagesizes import A4, landscape
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm, cm
from PIL import Image, ImageTk

class EditorProUX:
    def __init__(self, root):
        self.root = root
        self.root.title("Editor de Etiquetas Sabiá - Bordas Reforçadas")
        self.root.state('zoomed')
        
        self.config_file = 'config_etiquetas.ini'
        self.config = configparser.ConfigParser()
        self.carregar_config()

        self.escala = 3.0 
        self.setup_ui()
        self.reset_drag_data()

    def get_default_settings(self):
        return {
            'x': '10', 'y': '10', 'largura_cm': '7.5', 'altura_cm': '15.0', 'gap_x': '5',
            'texto': 'BEM VINDO', 'num_ini': '101', 'num_fim': '125',
            'fonte_txt': 'Arial', 'tamanho_txt': '14', 'bold_txt': '1',
            'fonte_num': 'Arial', 'tamanho_num': '70', 'bold_num': '1',
            'logo_x_rel': '12', 'logo_y_rel': '35',
            'num_x_rel': '37', 'num_y_rel': '130',
            'txt_x_rel': '37', 'txt_y_rel': '10'
        }

    def carregar_config(self):
        try:
            if not os.path.exists(self.config_file):
                self.config['Layout'] = self.get_default_settings()
            else:
                self.config.read(self.config_file)
        except:
            self.config['Layout'] = self.get_default_settings()

    def salvar_config(self, mostrar_aviso=True):
        try:
            self.config['Layout']['texto'] = self.texto_var.get()
            self.config['Layout']['num_ini'] = self.num_ini_var.get()
            self.config['Layout']['num_fim'] = self.num_fim_var.get()
            self.config['Layout']['largura_cm'] = self.largura_cm_var.get()
            self.config['Layout']['altura_cm'] = self.altura_cm_var.get()
            self.config['Layout']['gap_x'] = self.gap_x_var.get()
            self.config['Layout']['fonte_txt'] = self.combo_fontes_txt.get()
            self.config['Layout']['tamanho_txt'] = self.font_txt_size.get()
            self.config['Layout']['bold_txt'] = str(self.bold_txt_var.get())
            self.config['Layout']['fonte_num'] = self.combo_fontes_num.get()
            self.config['Layout']['tamanho_num'] = self.font_num_size.get()
            self.config['Layout']['bold_num'] = str(self.bold_num_var.get())
            self.config['Layout']['gap_y'] = self.gap_y_var.get()
            
            with open(self.config_file, 'w') as f:
                self.config.write(f)
            if mostrar_aviso: messagebox.showinfo("Sucesso", "Configurações salvas!")
        except Exception as e:
            if mostrar_aviso: messagebox.showerror("Erro", f"Erro ao salvar: {e}")

    def setup_ui(self):
        toolbar = tk.Frame(self.root, bg='#f8f9fa', pady=10, highlightbackground="#dee2e6", highlightthickness=1)
        toolbar.pack(side=tk.TOP, fill=tk.X)
        
        # --- Grupo Dimensões ---
        f_dim = tk.LabelFrame(toolbar, text=" Etiqueta (cm) ", bg='#f8f9fa', padx=5, pady=5)
        f_dim.pack(side=tk.LEFT, padx=5)
        tk.Label(f_dim, text="L:", bg='#f8f9fa').pack(side=tk.LEFT)
        self.largura_cm_var = tk.StringVar(value=self.config.get('Layout', 'largura_cm', fallback='7.5'))
        tk.Entry(f_dim, textvariable=self.largura_cm_var, width=4).pack(side=tk.LEFT, padx=2)
        tk.Label(f_dim, text="A:", bg='#f8f9fa').pack(side=tk.LEFT)
        self.altura_cm_var = tk.StringVar(value=self.config.get('Layout', 'altura_cm', fallback='15.0'))
        tk.Entry(f_dim, textvariable=self.altura_cm_var, width=4).pack(side=tk.LEFT, padx=2)
        tk.Label(f_dim, text="Espaç.(mm):", bg='#f8f9fa').pack(side=tk.LEFT)
        self.gap_x_var = tk.StringVar(value=self.config.get('Layout', 'gap_x', fallback='5'))
        tk.Entry(f_dim, textvariable=self.gap_x_var, width=3).pack(side=tk.LEFT, padx=2)

        # --- Grupo Título ---
        f_titulo = tk.LabelFrame(toolbar, text=" Título ", bg='#f8f9fa', padx=5, pady=5)
        f_titulo.pack(side=tk.LEFT, padx=5)
        self.texto_var = tk.StringVar(value=self.config.get('Layout', 'texto', fallback='BEM VINDO'))
        tk.Entry(f_titulo, textvariable=self.texto_var, width=12).pack(side=tk.LEFT, padx=2)
        self.combo_fontes_txt = ttk.Combobox(f_titulo, values=["Arial", "Courier", "Times"], width=8, state="readonly")
        self.combo_fontes_txt.set(self.config.get('Layout', 'fonte_txt', fallback='Arial'))
        self.combo_fontes_txt.pack(side=tk.LEFT, padx=2)
        self.font_txt_size = tk.StringVar(value=self.config.get('Layout', 'tamanho_txt', fallback='14'))
        tk.Entry(f_titulo, textvariable=self.font_txt_size, width=3).pack(side=tk.LEFT, padx=2)
        self.bold_txt_var = tk.IntVar(value=int(self.config.get('Layout', 'bold_txt', fallback='1')))
        tk.Checkbutton(f_titulo, text="B", font=("Arial", 8, "bold"), variable=self.bold_txt_var, command=self.renderizar_objetos, bg='#f8f9fa').pack(side=tk.LEFT)

        # --- Grupo Numeração ---
        f_num = tk.LabelFrame(toolbar, text=" Numeração ", bg='#f8f9fa', padx=5, pady=5)
        f_num.pack(side=tk.LEFT, padx=5)
        self.combo_fontes_num = ttk.Combobox(f_num, values=["Arial", "Courier", "Times"], width=8, state="readonly")
        self.combo_fontes_num.set(self.config.get('Layout', 'fonte_num', fallback='Arial'))
        self.combo_fontes_num.pack(side=tk.LEFT, padx=2)
        self.font_num_size = tk.StringVar(value=self.config.get('Layout', 'tamanho_num', fallback='70'))
        tk.Entry(f_num, textvariable=self.font_num_size, width=3).pack(side=tk.LEFT, padx=2)
        self.bold_num_var = tk.IntVar(value=int(self.config.get('Layout', 'bold_num', fallback='1')))
        tk.Checkbutton(f_num, text="B", font=("Arial", 8, "bold"), variable=self.bold_num_var, command=self.renderizar_objetos, bg='#f8f9fa').pack(side=tk.LEFT)

        # --- Grupo Sequência ---
        f_int = tk.LabelFrame(toolbar, text=" Sequência ", bg='#f8f9fa', padx=5, pady=5)
        f_int.pack(side=tk.LEFT, padx=5)
        self.num_ini_var = tk.StringVar(value=self.config.get('Layout', 'num_ini', fallback='101'))
        tk.Entry(f_int, textvariable=self.num_ini_var, width=5).pack(side=tk.LEFT, padx=2)
        self.num_fim_var = tk.StringVar(value=self.config.get('Layout', 'num_fim', fallback='125'))
        tk.Entry(f_int, textvariable=self.num_fim_var, width=5).pack(side=tk.LEFT, padx=2)
        self.lbl_contagem = tk.Label(f_int, text="0-etq", bg='#f8f9fa', fg='#666')
        self.lbl_contagem.pack(side=tk.LEFT, padx=5)
        self.num_ini_var.trace('w', lambda *_: self.atualizar_contagem())
        self.num_fim_var.trace('w', lambda *_: self.atualizar_contagem())

        # --- Grupo Opções ---
        f_opc = tk.LabelFrame(toolbar, text=" Opções ", bg='#f8f9fa', padx=5, pady=5)
        f_opc.pack(side=tk.LEFT, padx=5)
        self.mostrar_logo_var = tk.IntVar(value=1)
        tk.Checkbutton(f_opc, text="Logo", variable=self.mostrar_logo_var, command=self.renderizar_objetos, bg='#f8f9fa').pack(side=tk.LEFT)
        tk.Label(f_opc, text="Y(mm):", bg='#f8f9fa').pack(side=tk.LEFT)
        self.gap_y_var = tk.StringVar(value=self.config.get('Layout', 'gap_y', fallback='2'))
        tk.Entry(f_opc, textvariable=self.gap_y_var, width=3).pack(side=tk.LEFT, padx=2)

        tk.Button(toolbar, text="PDF", command=self.gerar_pdf, bg='#dc3545', fg='white', width=10).pack(side=tk.RIGHT, padx=15)
        tk.Button(toolbar, text="SALVAR", command=self.salvar_config, bg='#007bff', fg='white', width=8).pack(side=tk.RIGHT, padx=5)

        self.root.bind_class("Entry", "<FocusOut>", lambda e: self.renderizar_objetos())
        self.canvas = tk.Canvas(self.root, bg='#343a40', highlightthickness=0)
        self.canvas.pack(expand=True, fill=tk.BOTH)
        
        if os.path.exists("logofaz.png"):
            img = Image.open("logofaz.png")
            img = img.resize((int(50*self.escala), int(35*self.escala)), Image.Resampling.LANCZOS)
            self.logo_tk = ImageTk.PhotoImage(img)
        else: self.logo_tk = None

        self.atualizar_contagem()

    def atualizar_contagem(self):
        try:
            ini = int(self.num_ini_var.get())
            fim = int(self.num_fim_var.get())
            if fim >= ini:
                total = fim - ini + 1
                self.lbl_contagem.config(text=f"{total}-etq")
            else:
                self.lbl_contagem.config(text="inválido", fg='red')
        except:
            self.lbl_contagem.config(text="erro", fg='red')

        self.renderizar_objetos()

    def traduzir_fonte_pdf(self, nome_fonte, bold):
        base = "Helvetica" if nome_fonte == "Arial" else nome_fonte
        if base == "Times": base = "Times-Roman"
        if bold == 1:
            if base == "Helvetica": return "Helvetica-Bold"
            if base == "Courier": return "Courier-Bold"
            if base == "Times-Roman": return "Times-Bold"
        return base

    def renderizar_objetos(self):
        self.canvas.delete("all")
        self.canvas.create_rectangle(50, 50, 50 + (297 * self.escala), 50 + (210 * self.escala), fill='white', tags="folha")
        try:
            x_m = float(self.config.get('Layout', 'x', fallback='10')) * self.escala + 50
            y_m = float(self.config.get('Layout', 'y', fallback='10')) * self.escala + 50
            w_e = float(self.largura_cm_var.get()) * 10 * self.escala
            h_e = float(self.altura_cm_var.get()) * 10 * self.escala
            gx = float(self.gap_x_var.get()) * self.escala
            
            lx, ly = float(self.config.get('Layout', 'logo_x_rel')) * self.escala, float(self.config.get('Layout', 'logo_y_rel')) * self.escala
            nx, ny = float(self.config.get('Layout', 'num_x_rel')) * self.escala, float(self.config.get('Layout', 'num_y_rel')) * self.escala
            tx, ty = float(self.config.get('Layout', 'txt_x_rel')) * self.escala, float(self.config.get('Layout', 'txt_y_rel')) * self.escala

            e_t = "bold" if self.bold_txt_var.get() == 1 else "normal"
            e_n = "bold" if self.bold_num_var.get() == 1 else "normal"

            for c in range(3):
                x1, y1 = x_m + (c * (w_e + gx)), y_m
                x2, y2 = x1 + w_e, y1 + h_e
                # Bordas aumentadas para 4.0 no Canvas para visualização clara
                self.canvas.create_rectangle(x1, y1, x2, y2, outline="black", width=4.0, fill="white", tags="etq")
                self.canvas.create_text(x1 + tx, y1 + ty, text=self.texto_var.get(), font=(self.combo_fontes_txt.get(), int(float(self.font_txt_size.get())*self.escala/3), e_t), tags=("movivel_txt"))
                self.canvas.create_text(x1 + nx, y1 + ny, text=str(int(self.num_ini_var.get()) + c), font=(self.combo_fontes_num.get(), int(float(self.font_num_size.get())*self.escala/6), e_n), tags=("movivel_num"))
                if self.logo_tk and self.mostrar_logo_var.get():
                    self.canvas.create_image(x1 + lx, y1 + ly, image=self.logo_tk, anchor=tk.NW, tags=("movivel_logo"))
        except: pass

        self.canvas.tag_bind("movivel_logo", "<ButtonPress-1>", self.on_start_drag)
        self.canvas.tag_bind("movivel_logo", "<B1-Motion>", self.on_drag_logo)
        self.canvas.tag_bind("movivel_num", "<ButtonPress-1>", self.on_start_drag)
        self.canvas.tag_bind("movivel_num", "<B1-Motion>", self.on_drag_num)
        self.canvas.tag_bind("movivel_txt", "<ButtonPress-1>", self.on_start_drag)
        self.canvas.tag_bind("movivel_txt", "<B1-Motion>", self.on_drag_txt)

    def reset_drag_data(self): self._drag_data = {"x": 0, "y": 0}
    def on_start_drag(self, event): self._drag_data["x"], self._drag_data["y"] = event.x, event.y

    def on_drag_logo(self, event):
        dx, dy = (event.x - self._drag_data["x"]), (event.y - self._drag_data["y"])
        fator = 5
        self.config['Layout']['logo_x_rel'] = str(float(self.config.get('Layout', 'logo_x_rel', fallback='12')) + dx * fator)
        self.config['Layout']['logo_y_rel'] = str(float(self.config.get('Layout', 'logo_y_rel', fallback='35')) + dy * fator)
        self._drag_data["x"], self._drag_data["y"] = event.x, event.y
        self.renderizar_objetos()

    def on_drag_num(self, event):
        dx, dy = (event.x - self._drag_data["x"]), (event.y - self._drag_data["y"])
        fator = 5
        self.config['Layout']['num_x_rel'] = str(float(self.config.get('Layout', 'num_x_rel', fallback='37')) + dx * fator)
        self.config['Layout']['num_y_rel'] = str(float(self.config.get('Layout', 'num_y_rel', fallback='130')) + dy * fator)
        self._drag_data["x"], self._drag_data["y"] = event.x, event.y
        self.renderizar_objetos()

    def on_drag_txt(self, event):
        dx, dy = (event.x - self._drag_data["x"]), (event.y - self._drag_data["y"])
        fator = 5
        self.config['Layout']['txt_x_rel'] = str(float(self.config.get('Layout', 'txt_x_rel', fallback='37')) + dx * fator)
        self.config['Layout']['txt_y_rel'] = str(float(self.config.get('Layout', 'txt_y_rel', fallback='10')) + dy * fator)
        self._drag_data["x"], self._drag_data["y"] = event.x, event.y
        self.renderizar_objetos()

    def gerar_pdf(self):
        caminho = filedialog.asksaveasfilename(defaultextension=".pdf", initialfile="etiquetas_fazendinha.pdf", filetypes=[("Documento PDF", "*.pdf")])
        if not caminho: return
        try:
            self.salvar_config(mostrar_aviso=False)
            pdf = canvas.Canvas(caminho, pagesize=landscape(A4))
            largura_a4, altura_a4 = landscape(A4)
            l_etq, a_etq = float(self.largura_cm_var.get())*cm, float(self.altura_cm_var.get())*cm
            gx = float(self.gap_x_var.get())*mm
            x_ini, y_ini = float(self.config['Layout']['x'])*mm, float(self.config['Layout']['y'])*mm
            lx, ly = float(self.config['Layout']['logo_x_rel'])*mm, float(self.config['Layout']['logo_y_rel'])*mm
            nx, ny = float(self.config['Layout']['num_x_rel'])*mm, float(self.config['Layout']['num_y_rel'])*mm
            tx, ty = float(self.config['Layout']['txt_x_rel'])*mm, float(self.config['Layout']['txt_y_rel'])*mm
            gy = float(self.gap_y_var.get())*mm
            cont, fim = int(self.num_ini_var.get()), int(self.num_fim_var.get())
            
            # Validação
            if fim < cont:
                messagebox.showerror("Erro", "Número final deve ser maior ou igual ao inicial!")
                return
            
            while cont <= fim:
                for col in range(3):
                    if cont > fim: break
                    x, y = x_ini + col*(l_etq+gx), altura_a4 - y_ini - a_etq
                    # BORDAS REFORÇADAS: setLineWidth alterado para 4.0 para máxima visibilidade
                    pdf.setLineWidth(4.0); pdf.rect(x, y, l_etq, a_etq)
                    pdf.setFont(self.traduzir_fonte_pdf(self.combo_fontes_txt.get(), self.bold_txt_var.get()), int(self.font_txt_size.get()))
                    pdf.drawCentredString(x + tx, y + a_etq - ty, self.texto_var.get())
                    if self.logo_tk and self.mostrar_logo_var.get():
                        pdf.drawImage("logofaz.png", x + lx, y + a_etq - ly - 35*mm, width=50*mm, height=35*mm, mask='auto')
                    pdf.setFont(self.traduzir_fonte_pdf(self.combo_fontes_num.get(), self.bold_num_var.get()), int(self.font_num_size.get()))
                    pdf.drawCentredString(x + nx, y + a_etq - ny, str(cont))
                    cont += 1
                pdf.showPage()
            pdf.save()
            if os.path.exists(caminho): os.startfile(caminho)
        except Exception as e: messagebox.showerror("Erro PDF", f"Erro: {e}")

if __name__ == "__main__":
    root = tk.Tk(); app = EditorProUX(root); root.mainloop()