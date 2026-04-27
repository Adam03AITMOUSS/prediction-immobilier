# ============================================================
# app.py — APPLICATION DESKTOP COMPLÈTE (TKINTER)
# ImmoPredict v2.0
# ============================================================

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import matplotlib
matplotlib.use('TkAgg')
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
from matplotlib.figure import Figure
import numpy as np
import pandas as pd
import os
import sys
from datetime import datetime

# Ajouter le dossier ml/ au path pour trouver ml_engine
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'ml'))
from ml_engine import MLEngine


# ============================================================
# CONSTANTES DE STYLE
# ============================================================
class Theme:
    """Thèmes de couleurs pour l'application."""

    LIGHT = {
        'name': 'light',
        'bg': '#F0F2F5',
        'bg_secondary': '#FFFFFF',
        'bg_card': '#FFFFFF',
        'fg': '#1A1A2E',
        'fg_secondary': '#6C757D',
        'accent': '#2563EB',
        'accent_hover': '#1D4ED8',
        'accent_light': '#DBEAFE',
        'success': '#059669',
        'danger': '#DC2626',
        'warning': '#D97706',
        'border': '#E5E7EB',
        'input_bg': '#F9FAFB',
        'input_border': '#D1D5DB',
        'sidebar_bg': '#1E293B',
        'sidebar_fg': '#E2E8F0',
        'sidebar_active': '#2563EB',
        'sidebar_hover': '#334155',
        'header_bg': '#FFFFFF',
        'chart_bg': '#FFFFFF',
        'chart_fg': '#1A1A2E',
    }

    DARK = {
        'name': 'dark',
        'bg': '#0F172A',
        'bg_secondary': '#1E293B',
        'bg_card': '#1E293B',
        'fg': '#E2E8F0',
        'fg_secondary': '#94A3B8',
        'accent': '#3B82F6',
        'accent_hover': '#2563EB',
        'accent_light': '#1E3A5F',
        'success': '#10B981',
        'danger': '#EF4444',
        'warning': '#F59E0B',
        'border': '#334155',
        'input_bg': '#0F172A',
        'input_border': '#475569',
        'sidebar_bg': '#020617',
        'sidebar_fg': '#CBD5E1',
        'sidebar_active': '#3B82F6',
        'sidebar_hover': '#1E293B',
        'header_bg': '#1E293B',
        'chart_bg': '#1E293B',
        'chart_fg': '#E2E8F0',
    }


# ============================================================
# ÉCRAN DE LOGIN
# ============================================================
class LoginWindow:
    """Fenêtre de connexion avec authentification."""

    VALID_CREDENTIALS = {
        'admin': 'admin123',
        'user': 'user123',
        'demo': 'demo'
    }

    def __init__(self, root, on_success):
        self.root = root
        self.on_success = on_success
        self.theme = Theme.LIGHT

        self.root.title("ImmoPredict — Connexion")
        self.root.geometry("500x650")
        self.root.resizable(False, False)
        self.root.configure(bg=self.theme['bg'])
        self._center_window(500, 650)
        self._build_ui()

    def _center_window(self, w, h):
        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        x = (sw - w) // 2
        y = (sh - h) // 2
        self.root.geometry(f"{w}x{h}+{x}+{y}")

    def _build_ui(self):
        t = self.theme
        main = tk.Frame(self.root, bg=t['bg'])
        main.pack(expand=True, fill='both', padx=40, pady=30)

        # Logo
        logo_frame = tk.Frame(main, bg=t['accent'], width=90, height=90)
        logo_frame.pack(pady=(20, 10))
        logo_frame.pack_propagate(False)
        tk.Label(logo_frame, text="🏠", font=("Segoe UI Emoji", 36),
                 bg=t['accent'], fg='white').place(relx=0.5, rely=0.5, anchor='center')

        tk.Label(main, text="ImmoPredict", font=("Segoe UI", 28, "bold"),
                 bg=t['bg'], fg=t['fg']).pack(pady=(15, 2))
        tk.Label(main, text="Prédiction Immobilière Intelligente",
                 font=("Segoe UI", 11), bg=t['bg'], fg=t['fg_secondary']).pack(pady=(0, 30))

        card = tk.Frame(main, bg=t['bg_card'], highlightbackground=t['border'],
                        highlightthickness=1, padx=30, pady=25)
        card.pack(fill='x')

        tk.Label(card, text="Connexion", font=("Segoe UI", 16, "bold"),
                 bg=t['bg_card'], fg=t['fg']).pack(anchor='w', pady=(0, 20))

        tk.Label(card, text="Nom d'utilisateur", font=("Segoe UI", 10),
                 bg=t['bg_card'], fg=t['fg_secondary']).pack(anchor='w', pady=(0, 5))
        self.username_entry = tk.Entry(card, font=("Segoe UI", 12), bg=t['input_bg'],
                                       fg=t['fg'], insertbackground=t['fg'],
                                       highlightbackground=t['input_border'],
                                       highlightthickness=1, relief='flat', bd=8)
        self.username_entry.pack(fill='x', pady=(0, 15), ipady=4)
        self.username_entry.insert(0, "admin")

        tk.Label(card, text="Mot de passe", font=("Segoe UI", 10),
                 bg=t['bg_card'], fg=t['fg_secondary']).pack(anchor='w', pady=(0, 5))
        self.password_entry = tk.Entry(card, font=("Segoe UI", 12), show="●",
                                       bg=t['input_bg'], fg=t['fg'],
                                       insertbackground=t['fg'],
                                       highlightbackground=t['input_border'],
                                       highlightthickness=1, relief='flat', bd=8)
        self.password_entry.pack(fill='x', pady=(0, 5), ipady=4)
        self.password_entry.insert(0, "admin123")
        self.password_entry.bind('<Return>', lambda e: self._login())

        self.error_label = tk.Label(card, text="", font=("Segoe UI", 9),
                                     bg=t['bg_card'], fg=t['danger'])
        self.error_label.pack(pady=(5, 10))

        tk.Button(card, text="🔓  Se connecter", font=("Segoe UI", 12, "bold"),
                  bg=t['accent'], fg='white', activebackground=t['accent_hover'],
                  activeforeground='white', relief='flat', cursor='hand2',
                  command=self._login, padx=20, pady=8).pack(fill='x', pady=(5, 0), ipady=4)

        tk.Label(main, text="Identifiants : admin / admin123",
                 font=("Segoe UI", 9), bg=t['bg'], fg=t['fg_secondary']).pack(pady=(20, 0))

    def _login(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        if not username or not password:
            self.error_label.config(text="⚠️ Veuillez remplir tous les champs.")
            return
        if username in self.VALID_CREDENTIALS and \
                self.VALID_CREDENTIALS[username] == password:
            self.on_success(username)
        else:
            self.error_label.config(text="❌ Identifiants incorrects. Réessayez.")
            self.password_entry.delete(0, 'end')


# ============================================================
# APPLICATION PRINCIPALE
# ============================================================
class MainApplication:
    """Application principale avec sidebar, prédiction et visualisations."""

    def __init__(self, root, username):
        self.root = root
        self.username = username
        self.current_theme = Theme.LIGHT
        self.dark_mode = False
        self.current_page = None

        # Résoudre le chemin vers ml/ depuis application/
        ml_dir = os.path.join(os.path.dirname(__file__), '..', 'ml')
        models_dir = os.path.join(ml_dir, 'models')
        csv_path = os.path.join(os.path.dirname(__file__), '..', 'Housing.csv')
        self.engine = MLEngine(models_dir=models_dir, csv_path=csv_path)

        self.root.title("ImmoPredict — Tableau de Bord")
        self.root.geometry("1280x780")
        self.root.minsize(1100, 700)

        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        x = (sw - 1280) // 2
        y = (sh - 780) // 2
        self.root.geometry(f"1280x780+{x}+{y}")

        self._init_ml()
        self._build_ui()
        self._show_page('prediction')

    def _init_ml(self):
        try:
            self.engine.load_model()
            self.engine.load_data()
            self.model_loaded = True
        except Exception as ex:
            messagebox.showerror("Erreur", f"Impossible de charger le modèle:\n{ex}")
            self.model_loaded = False

    # -------------------------------------------------------
    # CONSTRUCTION INTERFACE
    # -------------------------------------------------------
    def _build_ui(self):
        t = self.current_theme
        self.main_container = tk.Frame(self.root, bg=t['bg'])
        self.main_container.pack(fill='both', expand=True)

        self._build_sidebar()

        self.content_area = tk.Frame(self.main_container, bg=t['bg'])
        self.content_area.pack(side='left', fill='both', expand=True)

        self._build_header()

        self.content_frame = tk.Frame(self.content_area, bg=t['bg'])
        self.content_frame.pack(fill='both', expand=True, padx=20, pady=10)

    def _build_sidebar(self):
        t = self.current_theme
        self.sidebar = tk.Frame(self.main_container, bg=t['sidebar_bg'], width=220)
        self.sidebar.pack(side='left', fill='y')
        self.sidebar.pack_propagate(False)

        logo_frame = tk.Frame(self.sidebar, bg=t['sidebar_bg'], pady=20)
        logo_frame.pack(fill='x')
        tk.Label(logo_frame, text="🏠", font=("Segoe UI Emoji", 28),
                 bg=t['sidebar_bg'], fg='white').pack()
        tk.Label(logo_frame, text="ImmoPredict", font=("Segoe UI", 16, "bold"),
                 bg=t['sidebar_bg'], fg='white').pack()
        tk.Label(logo_frame, text="v2.0", font=("Segoe UI", 9),
                 bg=t['sidebar_bg'], fg=t['fg_secondary']).pack()

        tk.Frame(self.sidebar, bg=t['border'], height=1).pack(fill='x', padx=15, pady=10)

        self.menu_buttons = {}
        menu_items = [
            ('prediction', '📊', 'Prédiction'),
            ('visualization', '📈', 'Visualisations'),
            ('history', '📋', 'Historique'),
            ('about', 'ℹ️', 'À propos'),
        ]

        for key, icon, label in menu_items:
            btn_frame = tk.Frame(self.sidebar, bg=t['sidebar_bg'], cursor='hand2')
            btn_frame.pack(fill='x', padx=10, pady=2)
            btn = tk.Label(btn_frame, text=f"  {icon}  {label}", font=("Segoe UI", 12),
                           bg=t['sidebar_bg'], fg=t['sidebar_fg'], anchor='w', padx=10, pady=10)
            btn.pack(fill='x')

            for widget in [btn_frame, btn]:
                widget.bind('<Button-1>', lambda e, k=key: self._show_page(k))
                widget.bind('<Enter>', lambda e, f=btn_frame, b=btn:
                            self._on_menu_hover(f, b, True))
                widget.bind('<Leave>', lambda e, f=btn_frame, b=btn, k=key:
                            self._on_menu_hover(f, b, False, k))
            self.menu_buttons[key] = (btn_frame, btn)

        tk.Frame(self.sidebar, bg=t['sidebar_bg']).pack(fill='both', expand=True)

        self.dark_mode_btn = tk.Label(self.sidebar, text="  🌙  Mode Sombre",
                                       font=("Segoe UI", 10), bg=t['sidebar_bg'],
                                       fg=t['sidebar_fg'], anchor='w', padx=20, pady=8,
                                       cursor='hand2')
        self.dark_mode_btn.pack(fill='x', padx=10, pady=2)
        self.dark_mode_btn.bind('<Button-1>', lambda e: self._toggle_dark_mode())

        csv_btn = tk.Label(self.sidebar, text="  📂  Charger CSV",
                           font=("Segoe UI", 10), bg=t['sidebar_bg'],
                           fg=t['sidebar_fg'], anchor='w', padx=20, pady=8, cursor='hand2')
        csv_btn.pack(fill='x', padx=10, pady=2)
        csv_btn.bind('<Button-1>', lambda e: self._load_csv())

        logout_btn = tk.Label(self.sidebar, text="  🚪  Déconnexion",
                              font=("Segoe UI", 10), bg=t['sidebar_bg'],
                              fg='#EF4444', anchor='w', padx=20, pady=8, cursor='hand2')
        logout_btn.pack(fill='x', padx=10, pady=(2, 15))
        logout_btn.bind('<Button-1>', lambda e: self._logout())

    def _build_header(self):
        t = self.current_theme
        self.header = tk.Frame(self.content_area, bg=t['header_bg'], height=60)
        self.header.pack(fill='x', padx=20, pady=(15, 5))
        self.header.pack_propagate(False)

        self.page_title = tk.Label(self.header, text="📊 Prédiction",
                                    font=("Segoe UI", 18, "bold"),
                                    bg=t['header_bg'], fg=t['fg'])
        self.page_title.pack(side='left', padx=10, pady=10)

        user_frame = tk.Frame(self.header, bg=t['header_bg'])
        user_frame.pack(side='right', padx=10)
        tk.Label(user_frame, text=f"👤 {self.username}", font=("Segoe UI", 11),
                 bg=t['header_bg'], fg=t['fg']).pack(side='left', padx=(0, 10))

        status = "✅ Modèle OK" if self.model_loaded else "❌ Modèle manquant"
        status_color = t['success'] if self.model_loaded else t['danger']
        tk.Label(user_frame, text=status, font=("Segoe UI", 9),
                 bg=t['header_bg'], fg=status_color).pack(side='left')

    # -------------------------------------------------------
    # NAVIGATION
    # -------------------------------------------------------
    def _on_menu_hover(self, frame, btn, entering, key=None):
        t = self.current_theme
        if entering:
            frame.config(bg=t['sidebar_hover'])
            btn.config(bg=t['sidebar_hover'])
        else:
            is_active = (key == self.current_page)
            bg = t['sidebar_active'] if is_active else t['sidebar_bg']
            frame.config(bg=bg)
            btn.config(bg=bg)

    def _show_page(self, page_name):
        t = self.current_theme
        for key, (frame, btn) in self.menu_buttons.items():
            if key == page_name:
                frame.config(bg=t['sidebar_active'])
                btn.config(bg=t['sidebar_active'], fg='white')
            else:
                frame.config(bg=t['sidebar_bg'])
                btn.config(bg=t['sidebar_bg'], fg=t['sidebar_fg'])

        self.current_page = page_name

        for widget in self.content_frame.winfo_children():
            widget.destroy()

        titles = {
            'prediction': '📊 Prédiction de Prix',
            'visualization': '📈 Visualisations',
            'history': '📋 Historique des Prédictions',
            'about': 'ℹ️ À propos'
        }
        self.page_title.config(text=titles.get(page_name, ''))

        if page_name == 'prediction':
            self._build_prediction_page()
        elif page_name == 'visualization':
            self._build_visualization_page()
        elif page_name == 'history':
            self._build_history_page()
        elif page_name == 'about':
            self._build_about_page()

    # -------------------------------------------------------
    # PAGE : PRÉDICTION
    # -------------------------------------------------------
    def _build_prediction_page(self):
        t = self.current_theme

        canvas = tk.Canvas(self.content_frame, bg=t['bg'], highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.content_frame, orient='vertical', command=canvas.yview)
        scrollable = tk.Frame(canvas, bg=t['bg'])
        scrollable.bind('<Configure>',
                        lambda e: canvas.configure(scrollregion=canvas.bbox('all')))
        canvas.create_window((0, 0), window=scrollable, anchor='nw')
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')

        # FIX: la fonction mousewheel était une méthode imbriquée avec self incorrect
        def _on_mousewheel(event):
            try:
                canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
            except tk.TclError:
                pass

        canvas.bind_all('<MouseWheel>', _on_mousewheel)

        # ---- FORMULAIRE ----
        form_card = tk.Frame(scrollable, bg=t['bg_card'],
                             highlightbackground=t['border'],
                             highlightthickness=1, padx=25, pady=20)
        form_card.pack(fill='x', pady=(0, 15))

        tk.Label(form_card, text="🏠 Caractéristiques du Bien",
                 font=("Segoe UI", 14, "bold"), bg=t['bg_card'], fg=t['fg']
                 ).pack(anchor='w', pady=(0, 15))

        form_grid = tk.Frame(form_card, bg=t['bg_card'])
        form_grid.pack(fill='x')

        self.form_vars = {}

        row1 = [
            ('area', 'Surface (sq ft)', 'entry', '5000'),
            ('bedrooms', 'Chambres', 'spinbox', '3', 1, 6),
            ('bathrooms', 'Salles de bain', 'spinbox', '2', 1, 4),
            ('stories', 'Étages', 'spinbox', '2', 1, 4),
        ]
        row2 = [
            ('parking', 'Parking', 'spinbox', '1', 0, 3),
            ('furnishingstatus', 'Ameublement', 'combo',
             ['furnished', 'semi-furnished', 'unfurnished']),
        ]
        checkboxes = [
            ('mainroad', 'Route principale'),
            ('guestroom', "Chambre d'amis"),
            ('basement', 'Sous-sol'),
            ('hotwaterheating', 'Chauff. eau chaude'),
            ('airconditioning', 'Climatisation'),
            ('prefarea', 'Quartier préféré'),
        ]

        # Ligne 1
        r1_frame = tk.Frame(form_grid, bg=t['bg_card'])
        r1_frame.pack(fill='x', pady=(0, 10))
        for item in row1:
            col = tk.Frame(r1_frame, bg=t['bg_card'])
            col.pack(side='left', expand=True, fill='x', padx=5)
            tk.Label(col, text=item[1], font=("Segoe UI", 10),
                     bg=t['bg_card'], fg=t['fg_secondary']).pack(anchor='w')
            if item[2] == 'entry':
                var = tk.StringVar(value=item[3])
                tk.Entry(col, textvariable=var, font=("Segoe UI", 12),
                         bg=t['input_bg'], fg=t['fg'], insertbackground=t['fg'],
                         highlightbackground=t['input_border'], highlightthickness=1,
                         relief='flat', bd=6).pack(fill='x', ipady=3)
            else:
                var = tk.StringVar(value=item[3])
                tk.Spinbox(col, textvariable=var, from_=item[4], to=item[5],
                           font=("Segoe UI", 12), bg=t['input_bg'], fg=t['fg'],
                           highlightbackground=t['input_border'], highlightthickness=1,
                           relief='flat', bd=6, width=5).pack(fill='x', ipady=3)
            self.form_vars[item[0]] = var

        # Ligne 2
        r2_frame = tk.Frame(form_grid, bg=t['bg_card'])
        r2_frame.pack(fill='x', pady=(0, 15))
        for item in row2:
            col = tk.Frame(r2_frame, bg=t['bg_card'])
            col.pack(side='left', expand=True, fill='x', padx=5)
            tk.Label(col, text=item[1], font=("Segoe UI", 10),
                     bg=t['bg_card'], fg=t['fg_secondary']).pack(anchor='w')
            if item[2] == 'spinbox':
                var = tk.StringVar(value=item[3])
                tk.Spinbox(col, textvariable=var, from_=item[4], to=item[5],
                           font=("Segoe UI", 12), bg=t['input_bg'], fg=t['fg'],
                           highlightbackground=t['input_border'], highlightthickness=1,
                           relief='flat', bd=6, width=5).pack(fill='x', ipady=3)
            else:
                # FIX: valeur par défaut était item[3][1] (index 1 = 'semi-furnished')
                var = tk.StringVar(value=item[3][1])
                ttk.Combobox(col, textvariable=var, values=item[3],
                             font=("Segoe UI", 12), state='readonly'
                             ).pack(fill='x', ipady=3)
            self.form_vars[item[0]] = var

        # Checkboxes
        tk.Label(form_grid, text="Options du bien :", font=("Segoe UI", 10, "bold"),
                 bg=t['bg_card'], fg=t['fg']).pack(anchor='w', pady=(5, 5))
        cb_frame = tk.Frame(form_grid, bg=t['bg_card'])
        cb_frame.pack(fill='x')
        for i, (key, label) in enumerate(checkboxes):
            var = tk.BooleanVar(value=False)
            tk.Checkbutton(cb_frame, text=label, variable=var, font=("Segoe UI", 10),
                           bg=t['bg_card'], fg=t['fg'], selectcolor=t['input_bg'],
                           activebackground=t['bg_card'], activeforeground=t['fg']
                           ).grid(row=i // 3, column=i % 3, sticky='w', padx=10, pady=3)
            self.form_vars[key] = var

        self.form_vars['mainroad'].set(True)
        self.form_vars['airconditioning'].set(True)

        # Boutons
        btn_frame = tk.Frame(form_card, bg=t['bg_card'])
        btn_frame.pack(fill='x', pady=(15, 0))
        tk.Button(btn_frame, text="🔮  Estimer le Prix", font=("Segoe UI", 13, "bold"),
                  bg=t['accent'], fg='white', activebackground=t['accent_hover'],
                  activeforeground='white', relief='flat', cursor='hand2', padx=30, pady=10,
                  command=self._do_prediction).pack(side='left')
        tk.Button(btn_frame, text="🔄 Réinitialiser", font=("Segoe UI", 11),
                  bg=t['fg_secondary'], fg='white', activebackground=t['border'],
                  relief='flat', cursor='hand2', padx=15, pady=10,
                  command=self._reset_form).pack(side='left', padx=(15, 0))

        # Choix du modèle
        model_frame = tk.Frame(form_card, bg=t['bg_card'])
        model_frame.pack(fill='x', pady=(10, 10))

        tk.Label(model_frame, text="🤖 Choisir le modèle",
                 font=("Segoe UI", 10, "bold"),
                 bg=t['bg_card'], fg=t['fg']).pack(anchor='w')

        self.selected_model = tk.StringVar()
        model_list = self.engine.get_available_models()
        if model_list:
            # FIX: sélectionner RandomForest par défaut si disponible
            default = "RandomForest" if "RandomForest" in model_list else model_list[0]
            self.selected_model.set(default)

        model_combo = ttk.Combobox(model_frame,
                                   textvariable=self.selected_model,
                                   values=model_list,
                                   state='readonly',
                                   font=("Segoe UI", 11))
        model_combo.pack(fill='x', ipady=3)
        # FIX: changer de modèle quand l'utilisateur sélectionne
        model_combo.bind('<<ComboboxSelected>>', self._on_model_change)

        # Résultat
        self.result_card = tk.Frame(scrollable, bg=t['bg_card'],
                                     highlightbackground=t['border'],
                                     highlightthickness=1, padx=25, pady=20)
        self.result_card.pack(fill='x', pady=(0, 15))

        tk.Label(self.result_card, text="💰 Résultat de l'Estimation",
                 font=("Segoe UI", 14, "bold"), bg=t['bg_card'], fg=t['fg']
                 ).pack(anchor='w', pady=(0, 10))

        self.result_label = tk.Label(self.result_card,
                                      text="Remplissez le formulaire et cliquez sur 'Estimer le Prix'",
                                      font=("Segoe UI", 12), bg=t['bg_card'],
                                      fg=t['fg_secondary'], wraplength=700)
        self.result_label.pack(anchor='w')

        self.result_price = tk.Label(self.result_card, text="",
                                      font=("Segoe UI", 36, "bold"),
                                      bg=t['bg_card'], fg=t['success'])
        self.result_price.pack(pady=10)

        self.result_details = tk.Label(self.result_card, text="",
                                        font=("Segoe UI", 10), bg=t['bg_card'],
                                        fg=t['fg_secondary'], wraplength=700, justify='left')
        self.result_details.pack(anchor='w')

        # Info modèle
        if self.model_loaded:
            info = self.engine.get_model_info()
            info_card = tk.Frame(scrollable, bg=t['bg_card'],
                                 highlightbackground=t['border'],
                                 highlightthickness=1, padx=25, pady=15)
            info_card.pack(fill='x', pady=(0, 15))
            tk.Label(info_card, text="🤖 Informations du Modèle",
                     font=("Segoe UI", 12, "bold"), bg=t['bg_card'], fg=t['fg']
                     ).pack(anchor='w', pady=(0, 10))
            stats_frame = tk.Frame(info_card, bg=t['bg_card'])
            stats_frame.pack(fill='x')
            algo = self.engine.current_model_name or "N/A"
            stats = [
                ("Précision (R²)", f"{info.get('r2_score', 0):.4f}"),
                ("Erreur moy. (MAE)", f"{info.get('mae', 0):,.0f}"),
                ("Échantillons", f"{info.get('data_stats', {}).get('n_samples', 'N/A')}"),
                ("Algorithme", algo),
            ]
            for label, value in stats:
                sf = tk.Frame(stats_frame, bg=t['accent_light'], padx=15, pady=10)
                sf.pack(side='left', expand=True, fill='x', padx=3)
                tk.Label(sf, text=label, font=("Segoe UI", 9),
                         bg=t['accent_light'], fg=t['fg_secondary']).pack()
                tk.Label(sf, text=value, font=("Segoe UI", 14, "bold"),
                         bg=t['accent_light'], fg=t['accent']).pack()

    def _on_model_change(self, event=None):
        """Change le modèle courant quand l'utilisateur le sélectionne."""
        selected = self.selected_model.get()
        if selected:
            try:
                self.engine.set_model(selected)
            except Exception as e:
                messagebox.showerror("Erreur", f"Changement de modèle impossible:\n{e}")

    def _do_prediction(self):
        """Exécute la prédiction avec le modèle ML sélectionné."""
        if not self.model_loaded:
            messagebox.showerror("Erreur", "Le modèle n'est pas chargé !")
            return

        t = self.current_theme

        # FIX: s'assurer que le modèle sélectionné est bien actif
        self._on_model_change()

        try:
            area = float(self.form_vars['area'].get())
            bedrooms = int(self.form_vars['bedrooms'].get())
            bathrooms = int(self.form_vars['bathrooms'].get())
            stories = int(self.form_vars['stories'].get())
            parking = int(self.form_vars['parking'].get())
            furnishing = self.form_vars['furnishingstatus'].get()

            mainroad = 'yes' if self.form_vars['mainroad'].get() else 'no'
            guestroom = 'yes' if self.form_vars['guestroom'].get() else 'no'
            basement = 'yes' if self.form_vars['basement'].get() else 'no'
            hotwater = 'yes' if self.form_vars['hotwaterheating'].get() else 'no'
            ac = 'yes' if self.form_vars['airconditioning'].get() else 'no'
            prefarea = 'yes' if self.form_vars['prefarea'].get() else 'no'

            if area <= 0:
                messagebox.showwarning("Attention", "La surface doit être positive.")
                return

            price = self.engine.predict(
                area, bedrooms, bathrooms, stories,
                mainroad, guestroom, basement, hotwater,
                ac, parking, prefarea, furnishing
            )

            self.result_label.config(text="✅ Estimation réalisée avec succès !",
                                     fg=t['success'])
            self.result_price.config(text=f"💰 {price:,.0f} DH", fg=t['success'])

            details = (
                f"📐 Surface: {area:,.0f} sq ft  |  🛏️ Chambres: {bedrooms}  |  "
                f"🚿 SdB: {bathrooms}  |  🏢 Étages: {stories}\n"
                f"🚗 Parking: {parking}  |  🏷️ Ameublement: {furnishing}  |  "
                f"🤖 Modèle: {self.engine.current_model_name}\n"
                f"📅 Date: {datetime.now().strftime('%d/%m/%Y %H:%M')}"
            )
            self.result_details.config(text=details)

        except ValueError as e:
            messagebox.showerror("Erreur de saisie",
                                 f"Vérifiez les valeurs saisies.\n\n{e}")
        except Exception as e:
            messagebox.showerror("Erreur", f"Erreur lors de la prédiction:\n{e}")

    def _reset_form(self):
        """Réinitialise le formulaire."""
        defaults = {'area': '5000', 'bedrooms': '3', 'bathrooms': '2',
                    'stories': '2', 'parking': '1', 'furnishingstatus': 'semi-furnished'}
        for key, val in defaults.items():
            self.form_vars[key].set(val)
        bool_defaults = {'mainroad': True, 'guestroom': False, 'basement': False,
                         'hotwaterheating': False, 'airconditioning': True, 'prefarea': False}
        for key, val in bool_defaults.items():
            self.form_vars[key].set(val)

        t = self.current_theme
        self.result_label.config(
            text="Remplissez le formulaire et cliquez sur 'Estimer le Prix'",
            fg=t['fg_secondary'])
        self.result_price.config(text="")
        self.result_details.config(text="")

    # -------------------------------------------------------
    # PAGE : VISUALISATIONS
    # -------------------------------------------------------
    def _build_visualization_page(self):
        t = self.current_theme

        notebook = ttk.Notebook(self.content_frame)
        notebook.pack(fill='both', expand=True)

        style = ttk.Style()
        style.configure('TNotebook', background=t['bg'])
        style.configure('TNotebook.Tab', font=("Segoe UI", 11), padding=[15, 8])

        tab1 = tk.Frame(notebook, bg=t['bg'])
        notebook.add(tab1, text="  📊 Prix vs Surface  ")
        self._chart_scatter(tab1)

        tab2 = tk.Frame(notebook, bg=t['bg'])
        notebook.add(tab2, text="  📈 Distribution des Prix  ")
        self._chart_distribution(tab2)

        tab3 = tk.Frame(notebook, bg=t['bg'])
        notebook.add(tab3, text="  📊 Prix par Caractéristique  ")
        self._chart_bar(tab3)

        tab4 = tk.Frame(notebook, bg=t['bg'])
        notebook.add(tab4, text="  🔥 Matrice de Corrélation  ")
        self._chart_correlation(tab4)

        tab5 = tk.Frame(notebook, bg=t['bg'])
        notebook.add(tab5, text="  📈 Évolution des Prix  ")
        self._chart_evolution(tab5)

    def _get_chart_style(self):
        t = self.current_theme
        return {
            'facecolor': t['chart_bg'],
            'text_color': t['chart_fg'],
            'grid_alpha': 0.3 if t['name'] == 'light' else 0.15,
        }

    def _chart_scatter(self, parent):
        s = self._get_chart_style()
        df = self.engine.get_price_data()

        fig = Figure(figsize=(10, 5.5), dpi=100, facecolor=s['facecolor'])
        ax = fig.add_subplot(111)
        ax.set_facecolor(s['facecolor'])

        scatter = ax.scatter(df['area'], df['price'], c=df['price'], cmap='RdYlGn',
                             alpha=0.6, edgecolors='grey', linewidth=0.5, s=40)
        z = np.polyfit(df['area'], df['price'], 1)
        p = np.poly1d(z)
        x_line = np.linspace(df['area'].min(), df['area'].max(), 100)
        ax.plot(x_line, p(x_line), 'r--', linewidth=2, alpha=0.8, label='Tendance')

        ax.set_title('Relation entre Surface et Prix', fontsize=14,
                      fontweight='bold', color=s['text_color'])
        ax.set_xlabel('Surface (sq ft)', fontsize=11, color=s['text_color'])
        ax.set_ylabel('Prix (PKR)', fontsize=11, color=s['text_color'])
        ax.tick_params(colors=s['text_color'])
        ax.legend(fontsize=10)
        ax.grid(True, alpha=s['grid_alpha'])
        fig.colorbar(scatter, ax=ax, label='Prix')
        fig.tight_layout()

        canvas = FigureCanvasTkAgg(fig, master=parent)
        canvas.draw()
        canvas.get_tk_widget().pack(fill='both', expand=True, padx=5, pady=5)
        NavigationToolbar2Tk(canvas, parent).update()

    def _chart_distribution(self, parent):
        s = self._get_chart_style()
        df = self.engine.get_price_data()

        fig = Figure(figsize=(10, 5.5), dpi=100, facecolor=s['facecolor'])

        ax1 = fig.add_subplot(121)
        ax1.set_facecolor(s['facecolor'])
        ax1.hist(df['price'], bins=30, color='#3B82F6', edgecolor='white', alpha=0.8)
        ax1.axvline(df['price'].mean(), color='red', linestyle='--', linewidth=2,
                    label=f"Moyenne: {df['price'].mean():,.0f}")
        ax1.axvline(df['price'].median(), color='green', linestyle='--', linewidth=2,
                    label=f"Médiane: {df['price'].median():,.0f}")
        ax1.set_title('Distribution des Prix', fontsize=13, fontweight='bold',
                      color=s['text_color'])
        ax1.set_xlabel('Prix (PKR)', color=s['text_color'])
        ax1.set_ylabel('Fréquence', color=s['text_color'])
        ax1.tick_params(colors=s['text_color'])
        ax1.legend(fontsize=9)
        ax1.grid(True, alpha=s['grid_alpha'])

        ax2 = fig.add_subplot(122)
        ax2.set_facecolor(s['facecolor'])
        ax2.boxplot(df['price'], vert=True, patch_artist=True,
                    boxprops=dict(facecolor='#DBEAFE', color='#3B82F6'),
                    medianprops=dict(color='red', linewidth=2),
                    whiskerprops=dict(color=s['text_color']),
                    capprops=dict(color=s['text_color']))
        ax2.set_title('Boxplot des Prix', fontsize=13, fontweight='bold',
                      color=s['text_color'])
        ax2.set_ylabel('Prix (PKR)', color=s['text_color'])
        ax2.tick_params(colors=s['text_color'])
        ax2.grid(True, alpha=s['grid_alpha'])
        fig.tight_layout()

        canvas = FigureCanvasTkAgg(fig, master=parent)
        canvas.draw()
        canvas.get_tk_widget().pack(fill='both', expand=True, padx=5, pady=5)
        NavigationToolbar2Tk(canvas, parent).update()

    def _chart_bar(self, parent):
        s = self._get_chart_style()
        df = self.engine.get_price_data()

        fig = Figure(figsize=(10, 5.5), dpi=100, facecolor=s['facecolor'])

        ax1 = fig.add_subplot(131)
        ax1.set_facecolor(s['facecolor'])
        means = df.groupby('bedrooms')['price'].mean()
        ax1.bar(means.index.astype(str), means.values, color='#06B6D4', edgecolor='white')
        ax1.set_title('Par Chambres', fontsize=11, fontweight='bold', color=s['text_color'])
        ax1.set_xlabel('Chambres', color=s['text_color'])
        ax1.set_ylabel('Prix moyen (PKR)', color=s['text_color'])
        ax1.tick_params(colors=s['text_color'])

        ax2 = fig.add_subplot(132)
        ax2.set_facecolor(s['facecolor'])
        means2 = df.groupby('stories')['price'].mean()
        ax2.bar(means2.index.astype(str), means2.values, color='#8B5CF6', edgecolor='white')
        ax2.set_title('Par Étages', fontsize=11, fontweight='bold', color=s['text_color'])
        ax2.set_xlabel('Étages', color=s['text_color'])
        ax2.tick_params(colors=s['text_color'])

        ax3 = fig.add_subplot(133)
        ax3.set_facecolor(s['facecolor'])
        means3 = df.groupby('furnishingstatus')['price'].mean().sort_values(ascending=False)
        colors_bar = ['#10B981', '#F59E0B', '#EF4444']
        ax3.bar(means3.index, means3.values, color=colors_bar[:len(means3)], edgecolor='white')
        ax3.set_title('Par Ameublement', fontsize=11, fontweight='bold', color=s['text_color'])
        ax3.tick_params(colors=s['text_color'], axis='x', rotation=20)
        fig.tight_layout()

        canvas = FigureCanvasTkAgg(fig, master=parent)
        canvas.draw()
        canvas.get_tk_widget().pack(fill='both', expand=True, padx=5, pady=5)
        NavigationToolbar2Tk(canvas, parent).update()

    def _chart_correlation(self, parent):
        s = self._get_chart_style()
        corr = self.engine.get_correlation_matrix()

        fig = Figure(figsize=(10, 7), dpi=100, facecolor=s['facecolor'])
        ax = fig.add_subplot(111)
        ax.set_facecolor(s['facecolor'])

        im = ax.imshow(corr.values, cmap='RdBu_r', aspect='auto', vmin=-1, vmax=1)
        ax.set_xticks(range(len(corr.columns)))
        ax.set_yticks(range(len(corr.columns)))
        ax.set_xticklabels(corr.columns, rotation=45, ha='right',
                           fontsize=8, color=s['text_color'])
        ax.set_yticklabels(corr.columns, fontsize=8, color=s['text_color'])

        for i in range(len(corr)):
            for j in range(len(corr)):
                val = corr.values[i, j]
                color = 'white' if abs(val) > 0.5 else s['text_color']
                ax.text(j, i, f'{val:.2f}', ha='center', va='center',
                        fontsize=7, color=color)

        ax.set_title('Matrice de Corrélation', fontsize=14,
                      fontweight='bold', color=s['text_color'])
        fig.colorbar(im, ax=ax, shrink=0.8)
        fig.tight_layout()

        canvas = FigureCanvasTkAgg(fig, master=parent)
        canvas.draw()
        canvas.get_tk_widget().pack(fill='both', expand=True, padx=5, pady=5)
        NavigationToolbar2Tk(canvas, parent).update()

    def _chart_evolution(self, parent):
        s = self._get_chart_style()
        df = self.engine.get_price_data()

        fig = Figure(figsize=(10, 5.5), dpi=100, facecolor=s['facecolor'])
        ax = fig.add_subplot(111)
        ax.set_facecolor(s['facecolor'])

        base_price = df['price'].mean()
        years = list(range(2015, 2026))
        np.random.seed(42)

        growth_rates = [0.0, 0.035, 0.042, 0.028, 0.055, 0.048,
                        -0.015, 0.062, 0.071, 0.038, 0.045]
        prices = [base_price]
        for rate in growth_rates[1:]:
            prices.append(prices[-1] * (1 + rate))

        upper = [p * 1.12 for p in prices]
        lower = [p * 0.88 for p in prices]

        ax.fill_between(years, lower, upper, alpha=0.15, color='#3B82F6',
                        label='Intervalle de confiance')
        ax.plot(years, prices, 'o-', color='#3B82F6', linewidth=2.5,
                markersize=8, label='Prix moyen estimé', markerfacecolor='white',
                markeredgewidth=2)

        for i in [0, 4, 7, 10]:
            ax.annotate(f'{prices[i]:,.0f}',
                        xy=(years[i], prices[i]),
                        xytext=(0, 15), textcoords='offset points',
                        ha='center', fontsize=8, color=s['text_color'],
                        fontweight='bold',
                        arrowprops=dict(arrowstyle='->', color=s['text_color'], lw=0.8))

        ax.set_title('Évolution Simulée des Prix Immobiliers (2015-2025)',
                      fontsize=14, fontweight='bold', color=s['text_color'])
        ax.set_xlabel('Année', fontsize=11, color=s['text_color'])
        ax.set_ylabel('Prix Moyen (PKR)', fontsize=11, color=s['text_color'])
        ax.tick_params(colors=s['text_color'])
        ax.legend(fontsize=10, loc='upper left')
        ax.grid(True, alpha=s['grid_alpha'])

        total_growth = ((prices[-1] - prices[0]) / prices[0]) * 100
        ax.text(0.98, 0.05, f'Croissance totale: +{total_growth:.1f}%',
                transform=ax.transAxes, fontsize=10, ha='right',
                color=s['text_color'], fontweight='bold',
                bbox=dict(boxstyle='round,pad=0.5', facecolor='#DBEAFE',
                          edgecolor='#3B82F6', alpha=0.8))

        fig.tight_layout()

        canvas = FigureCanvasTkAgg(fig, master=parent)
        canvas.draw()
        canvas.get_tk_widget().pack(fill='both', expand=True, padx=5, pady=5)
        NavigationToolbar2Tk(canvas, parent).update()

    # -------------------------------------------------------
    # PAGE : HISTORIQUE
    # -------------------------------------------------------
    def _build_history_page(self):
        t = self.current_theme

        header_card = tk.Frame(self.content_frame, bg=t['bg_card'],
                                highlightbackground=t['border'],
                                highlightthickness=1, padx=20, pady=15)
        header_card.pack(fill='x', pady=(0, 10))

        tk.Label(header_card, text="📋 Historique des Prédictions Effectuées",
                 font=("Segoe UI", 14, "bold"), bg=t['bg_card'], fg=t['fg']
                 ).pack(side='left')

        tk.Button(header_card, text="💾 Sauvegarder en CSV",
                  font=("Segoe UI", 10, "bold"), bg=t['success'], fg='white',
                  relief='flat', cursor='hand2', padx=15, pady=5,
                  command=self._save_predictions).pack(side='right')

        tk.Button(header_card, text="🗑️ Effacer tout",
                  font=("Segoe UI", 10), bg=t['danger'], fg='white',
                  relief='flat', cursor='hand2', padx=15, pady=5,
                  command=self._clear_history).pack(side='right', padx=(0, 10))

        history = self.engine.get_prediction_history()

        if not history:
            empty_frame = tk.Frame(self.content_frame, bg=t['bg_card'],
                                    highlightbackground=t['border'],
                                    highlightthickness=1, padx=40, pady=60)
            empty_frame.pack(fill='both', expand=True)
            tk.Label(empty_frame, text="📭", font=("Segoe UI Emoji", 48),
                     bg=t['bg_card'], fg=t['fg_secondary']).pack()
            tk.Label(empty_frame, text="Aucune prédiction effectuée",
                     font=("Segoe UI", 16), bg=t['bg_card'],
                     fg=t['fg_secondary']).pack(pady=10)
            tk.Label(empty_frame,
                     text="Allez dans l'onglet Prédiction pour estimer le prix d'un bien.",
                     font=("Segoe UI", 11), bg=t['bg_card'],
                     fg=t['fg_secondary']).pack()
            return

        tree_frame = tk.Frame(self.content_frame, bg=t['bg_card'],
                               highlightbackground=t['border'], highlightthickness=1)
        tree_frame.pack(fill='both', expand=True)

        columns = ('n', 'area', 'bedrooms', 'bathrooms', 'stories',
                   'parking', 'model', 'predicted_price')
        headers = ('#', 'Surface', 'Chambres', 'SdB', 'Étages',
                   'Parking', 'Modèle', 'Prix Prédit')

        style = ttk.Style()
        style.configure("Treeview", font=("Segoe UI", 10), rowheight=35,
                        background=t['bg_card'], foreground=t['fg'],
                        fieldbackground=t['bg_card'])
        style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"),
                        background=t['accent'], foreground='white')
        style.map("Treeview", background=[('selected', t['accent_light'])])

        tree = ttk.Treeview(tree_frame, columns=columns, show='headings', height=15)

        for col, header in zip(columns, headers):
            tree.heading(col, text=header, anchor='center')
            tree.column(col, anchor='center', width=110)

        tree.column('n', width=40)
        tree.column('predicted_price', width=160)

        for i, record in enumerate(history, 1):
            values = (
                i,
                f"{record.get('area', 0):,.0f}",
                record.get('bedrooms', 0),
                record.get('bathrooms', 0),
                record.get('stories', 0),
                record.get('parking', 0),
                record.get('model', 'N/A'),
                f"💰 {record.get('predicted_price', 0):,.0f}"
            )
            tag = 'even' if i % 2 == 0 else 'odd'
            tree.insert('', 'end', values=values, tags=(tag,))

        tree.tag_configure('even', background=t['accent_light'])
        tree.tag_configure('odd', background=t['bg_card'])

        scrollbar = ttk.Scrollbar(tree_frame, orient='vertical', command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)

        tree.pack(side='left', fill='both', expand=True, padx=5, pady=5)
        scrollbar.pack(side='right', fill='y', pady=5)

        summary_frame = tk.Frame(self.content_frame, bg=t['bg_card'],
                                  highlightbackground=t['border'],
                                  highlightthickness=1, padx=20, pady=10)
        summary_frame.pack(fill='x', pady=(10, 0))

        prices_list = [r.get('predicted_price', 0) for r in history]
        summary_text = (
            f"📊 Total: {len(history)} prédictions  |  "
            f"💰 Moyenne: {np.mean(prices_list):,.0f}  |  "
            f"⬇️ Min: {np.min(prices_list):,.0f}  |  "
            f"⬆️ Max: {np.max(prices_list):,.0f}"
        )
        tk.Label(summary_frame, text=summary_text, font=("Segoe UI", 11),
                 bg=t['bg_card'], fg=t['fg']).pack()

    def _save_predictions(self):
        history = self.engine.get_prediction_history()
        if not history:
            messagebox.showinfo("Info", "Aucune prédiction à sauvegarder.")
            return

        filepath = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
            initialfile=f"predictions_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        )
        if filepath:
            self.engine.save_predictions_to_csv(filepath)
            messagebox.showinfo("Succès",
                                f"✅ {len(history)} prédictions sauvegardées !\n\n{filepath}")

    def _clear_history(self):
        if not self.engine.get_prediction_history():
            messagebox.showinfo("Info", "L'historique est déjà vide.")
            return
        if messagebox.askyesno("Confirmation",
                               "Voulez-vous vraiment effacer tout l'historique ?"):
            self.engine.prediction_history.clear()
            self._show_page('history')

    # -------------------------------------------------------
    # PAGE : À PROPOS
    # -------------------------------------------------------
    def _build_about_page(self):
        t = self.current_theme

        canvas = tk.Canvas(self.content_frame, bg=t['bg'], highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.content_frame, orient='vertical', command=canvas.yview)
        scrollable = tk.Frame(canvas, bg=t['bg'])
        scrollable.bind('<Configure>',
                        lambda e: canvas.configure(scrollregion=canvas.bbox('all')))
        canvas.create_window((0, 0), window=scrollable, anchor='nw')
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')

        hero = tk.Frame(scrollable, bg=t['accent'], padx=40, pady=30)
        hero.pack(fill='x', pady=(0, 15))

        tk.Label(hero, text="🏠 ImmoPredict", font=("Segoe UI", 32, "bold"),
                 bg=t['accent'], fg='white').pack()
        tk.Label(hero, text="Application de Prédiction des Prix Immobiliers",
                 font=("Segoe UI", 14), bg=t['accent'], fg='#DBEAFE').pack(pady=(5, 0))
        tk.Label(hero, text="Version 2.0 — 2024",
                 font=("Segoe UI", 10), bg=t['accent'], fg='#93C5FD').pack(pady=(5, 0))

        desc_card = tk.Frame(scrollable, bg=t['bg_card'],
                              highlightbackground=t['border'],
                              highlightthickness=1, padx=25, pady=20)
        desc_card.pack(fill='x', pady=(0, 15))

        tk.Label(desc_card, text="📖 Description",
                 font=("Segoe UI", 14, "bold"), bg=t['bg_card'], fg=t['fg']
                 ).pack(anchor='w', pady=(0, 10))

        desc_text = (
            "ImmoPredict est une application desktop professionnelle qui utilise "
            "le Machine Learning pour prédire les prix immobiliers. Elle intègre "
            "4 modèles (Régression Linéaire, Arbre de Décision, KNN, Random Forest) "
            "entraînés sur un dataset de 545 propriétés avec 12 caractéristiques "
            "(surface, chambres, localisation, équipements, etc.).\n\n"
            "L'application offre une interface moderne avec authentification, "
            "formulaire de prédiction interactif, choix du modèle ML, visualisations "
            "graphiques intégrées, historique des estimations et mode sombre."
        )
        tk.Label(desc_card, text=desc_text, font=("Segoe UI", 11),
                 bg=t['bg_card'], fg=t['fg'], wraplength=700, justify='left'
                 ).pack(anchor='w')

        feat_card = tk.Frame(scrollable, bg=t['bg_card'],
                              highlightbackground=t['border'],
                              highlightthickness=1, padx=25, pady=20)
        feat_card.pack(fill='x', pady=(0, 15))

        tk.Label(feat_card, text="⚡ Fonctionnalités",
                 font=("Segoe UI", 14, "bold"), bg=t['bg_card'], fg=t['fg']
                 ).pack(anchor='w', pady=(0, 10))

        features = [
            ("🔐 Authentification", "Système de login sécurisé avec validation"),
            ("🔮 Prédiction ML", "4 modèles au choix (RF, DT, KNN, LinReg)"),
            ("📊 Visualisations", "5 graphiques interactifs intégrés (matplotlib)"),
            ("📋 Historique", "Suivi et export des prédictions en CSV"),
            ("🌙 Mode Sombre", "Interface adaptable jour/nuit"),
            ("📂 Import CSV", "Chargement de données personnalisées"),
            ("💾 Export", "Sauvegarde des résultats en fichier CSV"),
            ("🎨 Interface Pro", "Design moderne avec navigation sidebar"),
        ]

        feat_grid = tk.Frame(feat_card, bg=t['bg_card'])
        feat_grid.pack(fill='x')

        for i, (title, desc) in enumerate(features):
            f = tk.Frame(feat_grid, bg=t['accent_light'], padx=12, pady=8)
            f.grid(row=i // 2, column=i % 2, sticky='nsew', padx=4, pady=4)
            feat_grid.columnconfigure(i % 2, weight=1)

            tk.Label(f, text=title, font=("Segoe UI", 10, "bold"),
                     bg=t['accent_light'], fg=t['accent']).pack(anchor='w')
            tk.Label(f, text=desc, font=("Segoe UI", 9),
                     bg=t['accent_light'], fg=t['fg_secondary']).pack(anchor='w')

        # Technologies
        tech_card = tk.Frame(scrollable, bg=t['bg_card'],
                              highlightbackground=t['border'],
                              highlightthickness=1, padx=25, pady=20)
        tech_card.pack(fill='x', pady=(0, 15))

        tk.Label(tech_card, text="🛠️ Technologies Utilisées",
                 font=("Segoe UI", 14, "bold"), bg=t['bg_card'], fg=t['fg']
                 ).pack(anchor='w', pady=(0, 10))

        technologies = [
            ("Python 3.x", "Langage de programmation principal"),
            ("Tkinter", "Interface graphique desktop native"),
            ("Scikit-Learn", "Machine Learning — RF, DT, KNN, LinReg"),
            ("Pandas / NumPy", "Manipulation et analyse de données"),
            ("Matplotlib", "Visualisations et graphiques interactifs"),
            ("Pickle", "Sérialisation et sauvegarde des modèles ML"),
        ]

        tech_grid = tk.Frame(tech_card, bg=t['bg_card'])
        tech_grid.pack(fill='x')

        for tech, desc in technologies:
            row_frame = tk.Frame(tech_grid, bg=t['bg_card'], pady=4)
            row_frame.pack(fill='x')
            tk.Label(row_frame, text="  ▸  ", font=("Segoe UI", 10),
                     bg=t['bg_card'], fg=t['accent']).pack(side='left')
            tk.Label(row_frame, text=tech, font=("Segoe UI", 10, "bold"),
                     bg=t['bg_card'], fg=t['fg']).pack(side='left')
            tk.Label(row_frame, text=f"  —  {desc}", font=("Segoe UI", 10),
                     bg=t['bg_card'], fg=t['fg_secondary']).pack(side='left')

        # Performance des modèles
        if self.model_loaded:
            model_card = tk.Frame(scrollable, bg=t['bg_card'],
                                   highlightbackground=t['border'],
                                   highlightthickness=1, padx=25, pady=20)
            model_card.pack(fill='x', pady=(0, 15))

            tk.Label(model_card, text="📊 Performance des Modèles",
                     font=("Segoe UI", 14, "bold"), bg=t['bg_card'], fg=t['fg']
                     ).pack(anchor='w', pady=(0, 10))

            # Tableau comparatif des modèles
            perf_frame = tk.Frame(model_card, bg=t['bg_card'])
            perf_frame.pack(fill='x', pady=(0, 15))

            headers_perf = ['Modèle', 'R² Score', 'MAE (PKR)']
            for j, h in enumerate(headers_perf):
                tk.Label(perf_frame, text=h, font=("Segoe UI", 10, "bold"),
                         bg=t['accent'], fg='white', padx=15, pady=5
                         ).grid(row=0, column=j, sticky='nsew', padx=1, pady=1)

            for i, (mname, mdata) in enumerate(self.engine.models.items(), 1):
                r2 = mdata.get('r2_score', 0)
                mae = mdata.get('mae', 0)
                row_bg = t['accent_light'] if i % 2 == 0 else t['bg_card']
                tk.Label(perf_frame, text=mname, font=("Segoe UI", 10),
                         bg=row_bg, fg=t['fg'], padx=15, pady=5
                         ).grid(row=i, column=0, sticky='nsew', padx=1, pady=1)
                tk.Label(perf_frame, text=f"{r2:.4f}", font=("Segoe UI", 10),
                         bg=row_bg, fg=t['success' if r2 > 0.6 else 'warning'], padx=15, pady=5
                         ).grid(row=i, column=1, sticky='nsew', padx=1, pady=1)
                tk.Label(perf_frame, text=f"{mae:,.0f}", font=("Segoe UI", 10),
                         bg=row_bg, fg=t['fg'], padx=15, pady=5
                         ).grid(row=i, column=2, sticky='nsew', padx=1, pady=1)

            for j in range(3):
                perf_frame.columnconfigure(j, weight=1)

            # Graphique importance (RandomForest)
            info = self.engine.get_model_info()
            importances = info.get('feature_importances', {})
            if importances:
                imp_fig = Figure(figsize=(8, 4), dpi=100, facecolor=t['bg_card'])
                imp_ax = imp_fig.add_subplot(111)
                imp_ax.set_facecolor(t['bg_card'])

                sorted_imp = sorted(importances.items(), key=lambda x: x[1])
                names = [x[0] for x in sorted_imp]
                values = [x[1] for x in sorted_imp]

                imp_ax.barh(names, values, color='#3B82F6', edgecolor='white', height=0.6)
                imp_ax.set_title('Importance des Variables (modèle courant)',
                                 fontsize=12, fontweight='bold', color=t['fg'])
                imp_ax.set_xlabel('Importance', color=t['fg'])
                imp_ax.tick_params(colors=t['fg'], labelsize=9)

                for i_bar, (name, val) in enumerate(sorted_imp):
                    imp_ax.text(val + 0.001, i_bar, f'{val:.3f}',
                                va='center', fontsize=8, color=t['fg'])

                imp_fig.tight_layout()
                imp_canvas = FigureCanvasTkAgg(imp_fig, master=model_card)
                imp_canvas.draw()
                imp_canvas.get_tk_widget().pack(fill='x', padx=5, pady=5)

        # Footer
        footer_card = tk.Frame(scrollable, bg=t['accent_light'], padx=25, pady=15)
        footer_card.pack(fill='x', pady=(0, 15))

        tk.Label(footer_card, text="💻 Développé avec Python & Scikit-Learn",
                 font=("Segoe UI", 10), bg=t['accent_light'], fg=t['accent']).pack()
        tk.Label(footer_card, text="📧 Contact : immopredict@example.com",
                 font=("Segoe UI", 9), bg=t['accent_light'], fg=t['fg_secondary']).pack(pady=(2, 0))
        tk.Label(footer_card, text="© 2024 ImmoPredict — Tous droits réservés",
                 font=("Segoe UI", 9), bg=t['accent_light'], fg=t['fg_secondary']).pack(pady=(2, 0))

    # -------------------------------------------------------
    # MODE SOMBRE
    # -------------------------------------------------------
    def _toggle_dark_mode(self):
        self.dark_mode = not self.dark_mode

        if self.dark_mode:
            self.current_theme = Theme.DARK
            self.dark_mode_btn.config(text="  ☀️  Mode Clair")
        else:
            self.current_theme = Theme.LIGHT
            self.dark_mode_btn.config(text="  🌙  Mode Sombre")

        current = self.current_page
        self.main_container.destroy()
        self._build_ui()
        self._show_page(current if current else 'prediction')

    # -------------------------------------------------------
    # CHARGER CSV
    # -------------------------------------------------------
    def _load_csv(self):
        filepath = filedialog.askopenfilename(
            title="Sélectionner un fichier CSV",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )

        if not filepath:
            return

        try:
            df = self.engine.load_custom_csv(filepath)
            messagebox.showinfo(
                "CSV Chargé",
                f"✅ Fichier chargé avec succès !\n\n"
                f"📄 Fichier : {os.path.basename(filepath)}\n"
                f"📊 Dimensions : {df.shape[0]} lignes × {df.shape[1]} colonnes\n"
                f"📋 Colonnes : {', '.join(df.columns[:6])}..."
            )
            if self.current_page == 'visualization':
                self._show_page('visualization')
        except Exception as e:
            messagebox.showerror("Erreur de chargement",
                                 f"❌ Impossible de charger le fichier :\n\n{e}")

    # -------------------------------------------------------
    # DÉCONNEXION
    # -------------------------------------------------------
    def _logout(self):
        if messagebox.askyesno("Déconnexion", "Voulez-vous vraiment vous déconnecter ?"):
            # FIX: détruire uniquement main_container (header est dans content_area qui en fait partie)
            self.main_container.destroy()

            self.root.geometry("500x650")
            self.root.resizable(False, False)
            self.root.configure(bg=Theme.LIGHT['bg'])

            sw = self.root.winfo_screenwidth()
            sh = self.root.winfo_screenheight()
            x = (sw - 500) // 2
            y = (sh - 650) // 2
            self.root.geometry(f"500x650+{x}+{y}")

            LoginWindow(self.root, lambda username: self._on_login_success(username))

    def _on_login_success(self, username):
        for widget in self.root.winfo_children():
            widget.destroy()
        self.root.resizable(True, True)
        MainApplication(self.root, username)


# ============================================================
# LANCEUR PRINCIPAL
# ============================================================
class AppLauncher:
    """Lanceur de l'application."""

    def __init__(self):
        self.root = tk.Tk()
        self.root.withdraw()

        self._check_dependencies()

        self.root.deiconify()
        LoginWindow(self.root, self._on_login_success)
        self.root.mainloop()

    def _check_dependencies(self):
        missing = []
        for pkg in ['pandas', 'numpy', 'sklearn', 'matplotlib']:
            try:
                __import__(pkg)
            except ImportError:
                missing.append(pkg)

        if missing:
            temp = tk.Tk()
            temp.withdraw()
            messagebox.showerror(
                "Dépendances manquantes",
                f"Les bibliothèques suivantes sont manquantes :\n\n"
                f"  {', '.join(missing)}\n\n"
                f"Installez-les avec :\n  pip install {' '.join(missing)}",
                parent=temp
            )
            temp.destroy()
            sys.exit(1)

    def _on_login_success(self, username):
        for widget in self.root.winfo_children():
            widget.destroy()
        self.root.resizable(True, True)
        MainApplication(self.root, username)


# ============================================================
# POINT D'ENTRÉE
# ============================================================
if __name__ == "__main__":
    print("=" * 60)
    print("   ImmoPredict — Lancement de l'application")
    print("=" * 60)
    print()
    print("  Identifiants disponibles :")
    print("    • admin / admin123")
    print("    • user  / user123")
    print("    • demo  / demo")
    print()
    print("=" * 60)

    AppLauncher()
