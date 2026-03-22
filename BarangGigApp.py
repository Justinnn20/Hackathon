import customtkinter as ctk
from PIL import Image
import os
from tkcalendar import DateEntry 

ctk.set_appearance_mode("light")
BARANG_BLUE = "#00338D"
GIG_ORANGE = "#FF8210"
WHITE = "#FFFFFF"
INPUT_BG = "#F0F2F5"
LIGHT_BLUE_BOX = "#E8F0FE" 

class BarangGigApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("BarangGig")
        self.geometry("400x800") 
        self.configure(fg_color=WHITE)
        self.resizable(False, False)

        self.user_role = ctk.StringVar(value="Gig Seeker")

        self.container = ctk.CTkFrame(self, fg_color=WHITE, corner_radius=0)
        self.container.pack(side="top", fill="both", expand=True)
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

        self.frames = {}
        # Lahat ng screens ay narito para sa navigation
        for F in (WelcomeScreen, LoginScreen, RegisterScreen, DashboardScreen, ApplyDetailScreen, AdminScreen):
            page_name = F.__name__
            frame = F(parent=self.container, controller=self)
            self.frames[page_name] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame("WelcomeScreen")

    def show_frame(self, page_name):
        frame = self.frames[page_name]
        frame.tkraise()

class WelcomeScreen(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent, fg_color=WHITE, corner_radius=0)
        self.controller = controller

        try:
            logo_img = ctk.CTkImage(light_image=Image.open("logo.png"), size=(80, 70))
            ctk.CTkLabel(self, image=logo_img, text="").pack(pady=(40, 5))
        except:
            ctk.CTkLabel(self, text="🏠", font=("Arial", 50)).pack(pady=(40, 5))

        header_f = ctk.CTkFrame(self, fg_color="transparent")
        header_f.pack()
        ctk.CTkLabel(header_f, text="BARANG", font=("Arial", 30, "bold"), text_color=BARANG_BLUE).pack(side="left")
        ctk.CTkLabel(header_f, text="GIG", font=("Arial", 30, "bold"), text_color=GIG_ORANGE).pack(side="left")
        ctk.CTkLabel(self, text="Hanap-trabaho sa Barangay!", font=("Arial", 11, "bold"), text_color=BARANG_BLUE).pack()

        welcome_f = ctk.CTkFrame(self, fg_color="transparent")
        welcome_f.pack(pady=(35, 0))
        ctk.CTkLabel(welcome_f, text="Welcome to Barang", font=("Arial", 26, "bold"), text_color=BARANG_BLUE).pack(side="left")
        ctk.CTkLabel(welcome_f, text="Gig", font=("Arial", 26, "bold"), text_color=GIG_ORANGE).pack(side="left")

        try:
            illu_img = ctk.CTkImage(light_image=Image.open("circletao.png"), size=(220, 210))
            ctk.CTkLabel(self, image=illu_img, text="").pack(pady=20)
        except:
            ctk.CTkLabel(self, text="[ Image Missing ]", text_color="gray").pack(pady=20)

        self.role_menu = ctk.CTkOptionMenu(self, values=["Admin", "Gig Seeker"], variable=controller.user_role,
                                           command=self.update_dropdown, fg_color="#F0F0F0", text_color="#666666",
                                           button_color="#F0F0F0", width=340, height=45, anchor="center")
        self.role_menu.pack(pady=10)

        ctk.CTkButton(self, text="Log in", fg_color=BARANG_BLUE, width=340, height=55, corner_radius=8, 
                      command=lambda: controller.show_frame("LoginScreen")).pack(pady=(20, 10))
        
        ctk.CTkButton(self, text="Register", fg_color=WHITE, text_color=BARANG_BLUE, border_color=BARANG_BLUE, 
                      border_width=2, width=340, height=55, corner_radius=8, 
                      command=lambda: controller.show_frame("RegisterScreen")).pack(pady=10)

    def update_dropdown(self, choice):
        if choice == "Admin": self.role_menu.configure(fg_color=BARANG_BLUE, text_color=WHITE)
        elif choice == "Gig Seeker": self.role_menu.configure(fg_color=GIG_ORANGE, text_color=WHITE)

class LoginScreen(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent, fg_color=WHITE, corner_radius=0)
        self.controller = controller
        self.show_pass = False 

        ctk.CTkButton(self, text="⬅", fg_color="transparent", text_color=BARANG_BLUE, width=30,
                      command=lambda: controller.show_frame("WelcomeScreen")).pack(anchor="nw", padx=10, pady=10)

        try:
            logo_img = ctk.CTkImage(light_image=Image.open("logo.png"), size=(80, 70))
            ctk.CTkLabel(self, image=logo_img, text="").pack(pady=(5, 0))
        except: pass
        
        header_f = ctk.CTkFrame(self, fg_color="transparent")
        header_f.pack()
        ctk.CTkLabel(header_f, text="BARANG", font=("Arial", 22, "bold"), text_color=BARANG_BLUE).pack(side="left")
        ctk.CTkLabel(header_f, text="GIG", font=("Arial", 22, "bold"), text_color=GIG_ORANGE).pack(side="left")

        self.card = ctk.CTkFrame(self, fg_color=WHITE, corner_radius=20, border_color="#E0E0E0", border_width=1)
        self.card.pack(pady=20, padx=25, fill="both", expand=True)

        title_f = ctk.CTkFrame(self.card, fg_color="transparent")
        title_f.pack(pady=(20, 0))
        ctk.CTkLabel(title_f, text="Log in to Barang", font=("Arial", 20, "bold"), text_color=BARANG_BLUE).pack(side="left")
        ctk.CTkLabel(title_f, text="Gig", font=("Arial", 20, "bold"), text_color=GIG_ORANGE).pack(side="left")
        ctk.CTkLabel(self.card, text="Welcome back! Provide your details.", font=("Arial", 11, "bold"), text_color=BARANG_BLUE).pack(pady=(0, 20))

        ctk.CTkLabel(self.card, text="Username", font=("Arial", 12, "bold"), text_color="black").pack(anchor="w", padx=30)
        self.user_entry = ctk.CTkEntry(self.card, placeholder_text="", width=280, height=40, border_color="#D0D0D0")
        self.user_entry.pack(pady=(5, 15))

        ctk.CTkLabel(self.card, text="Password", font=("Arial", 12, "bold"), text_color="black").pack(anchor="w", padx=30)
        pass_f = ctk.CTkFrame(self.card, fg_color="transparent")
        pass_f.pack(pady=(5, 10))
        self.pass_entry = ctk.CTkEntry(pass_f, placeholder_text="**********", show="*", width=280, height=40, fg_color=LIGHT_BLUE_BOX, border_color="#D0D0D0")
        self.pass_entry.pack(side="left")
        self.eye_btn = ctk.CTkButton(pass_f, text="👁", width=30, height=30, fg_color="transparent", text_color="gray", command=self.toggle_pass)
        self.eye_btn.place(relx=1.0, rely=0.5, anchor="e", x=-5)

        row_f = ctk.CTkFrame(self.card, fg_color="transparent")
        row_f.pack(fill="x", padx=30)
        ctk.CTkCheckBox(row_f, text="Remember Me", font=("Arial", 11), checkbox_width=18, checkbox_height=18).pack(side="left")
        ctk.CTkLabel(row_f, text="Forgot Password?", font=("Arial", 11), text_color=BARANG_BLUE, cursor="hand2").pack(side="right")

        ctk.CTkButton(self.card, text="Sign In", fg_color=BARANG_BLUE, font=("Arial", 16, "bold"), width=280, height=45, corner_radius=8,
                      command=self.handle_login).pack(pady=20)

        f_f = ctk.CTkFrame(self, fg_color="transparent")
        f_f.pack(pady=10)
        ctk.CTkLabel(f_f, text="Don't have an account? ").pack(side="left")
        link = ctk.CTkLabel(f_f, text="Sign Up", font=("Arial", 11, "bold"), text_color=BARANG_BLUE, cursor="hand2")
        link.pack(side="left")
        link.bind("<Button-1>", lambda e: controller.show_frame("RegisterScreen"))

    def handle_login(self):
        role = self.controller.user_role.get()
        if role == "Gig Seeker": self.controller.show_frame("DashboardScreen")
        else: self.controller.show_frame("AdminScreen")

    def toggle_pass(self):
        if self.show_pass:
            self.pass_entry.configure(show="*")
            self.eye_btn.configure(text="👁")
            self.show_pass = False
        else:
            self.pass_entry.configure(show="")
            self.eye_btn.configure(text="🔒")   
            self.show_pass = True

class RegisterScreen(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent, fg_color=WHITE, corner_radius=0)
        self.controller = controller
        self.show_p = False 

        def validate_num(P):
            if P == "" or P.isdigit(): return True
            return False
        vcmd = (self.register(validate_num), '%P')

        ctk.CTkButton(self, text="⬅", fg_color="transparent", text_color=BARANG_BLUE, width=30,
                      command=lambda: controller.show_frame("WelcomeScreen")).pack(anchor="nw", padx=10, pady=5)

        self.card = ctk.CTkFrame(self, fg_color=WHITE, corner_radius=20, border_color="#E0E0E0", border_width=1)
        self.card.pack(pady=10, padx=20, fill="both", expand=True)

        ctk.CTkLabel(self.card, text="Create Your Account", font=("Arial", 22, "bold"), text_color=BARANG_BLUE).pack(pady=(15, 0))
        ctk.CTkLabel(self.card, text="Join Baranggig and start your journey!", font=("Arial", 11, "bold"), text_color=BARANG_BLUE).pack(pady=(0, 15))

        form_f = ctk.CTkFrame(self.card, fg_color="transparent")
        form_f.pack(fill="x", padx=20, pady=10)
        form_f.columnconfigure((0, 1), weight=1)

        ctk.CTkLabel(form_f, text="Name", font=("Arial", 11, "bold")).grid(row=0, column=0, columnspan=2, sticky="w")
        self.name_e = ctk.CTkEntry(form_f, placeholder_text="", height=35)
        self.name_e.grid(row=1, column=0, columnspan=2, sticky="ew", pady=(0, 10))

        ctk.CTkLabel(form_f, text="Address", font=("Arial", 11, "bold")).grid(row=2, column=0, sticky="w")
        ctk.CTkLabel(form_f, text="Birthdate", font=("Arial", 11, "bold")).grid(row=2, column=1, sticky="w", padx=(10, 0))
        self.addr_e = ctk.CTkEntry(form_f, placeholder_text="4 St., Barangay, City", height=35)
        self.addr_e.grid(row=3, column=0, sticky="ew", pady=(0, 10))
        self.bday_e = DateEntry(form_f, width=12, background='darkblue', foreground='white', borderwidth=2)
        self.bday_e.grid(row=3, column=1, sticky="ew", pady=(0, 10), padx=(10, 0))

        ctk.CTkLabel(form_f, text="Contact Number", font=("Arial", 11, "bold")).grid(row=4, column=0, sticky="w")
        ctk.CTkLabel(form_f, text="Username", font=("Arial", 11, "bold")).grid(row=4, column=1, sticky="w", padx=(10, 0))
        self.cont_e = ctk.CTkEntry(form_f, placeholder_text="0912...", height=35, validate="key", validatecommand=vcmd)
        self.cont_e.grid(row=5, column=0, sticky="ew", pady=(0, 10))
        self.user_e = ctk.CTkEntry(form_f, placeholder_text="", height=35)
        self.user_e.grid(row=5, column=1, sticky="ew", pady=(0, 10), padx=(10, 0))

        ctk.CTkLabel(form_f, text="Password", font=("Arial", 11, "bold")).grid(row=6, column=0, sticky="w")
        ctk.CTkLabel(form_f, text="Confirm Password", font=("Arial", 11, "bold")).grid(row=6, column=1, sticky="w", padx=(10, 0))
        
        p_frame = ctk.CTkFrame(form_f, fg_color="transparent")
        p_frame.grid(row=7, column=0, sticky="ew")
        self.pass_e = ctk.CTkEntry(p_frame, placeholder_text="**", show="*", height=35, fg_color=LIGHT_BLUE_BOX)
        self.pass_e.pack(side="left", fill="x", expand=True)
        ctk.CTkButton(p_frame, text="👁", width=25, fg_color="transparent", text_color="gray", command=lambda: self.toggle_eye(self.pass_e)).place(relx=1.0, rely=0.5, anchor="e", x=-5)

        cp_frame = ctk.CTkFrame(form_f, fg_color="transparent")
        cp_frame.grid(row=7, column=1, sticky="ew", padx=(10, 0))
        self.conf_e = ctk.CTkEntry(cp_frame, placeholder_text="**", show="*", height=35, fg_color=LIGHT_BLUE_BOX)
        self.conf_e.pack(side="left", fill="x", expand=True)
        ctk.CTkButton(cp_frame, text="👁", width=25, fg_color="transparent", text_color="gray", command=lambda: self.toggle_eye(self.conf_e)).place(relx=1.0, rely=0.5, anchor="e", x=-5)

        self.check_v = ctk.StringVar(value="off")
        ctk.CTkCheckBox(self.card, text="I agree to Terms & Conditions", font=("Arial", 10), variable=self.check_v, checkbox_width=16, checkbox_height=16).pack(pady=5)

        ctk.CTkButton(self.card, text="Register", fg_color=BARANG_BLUE, font=("Arial", 15, "bold"), width=280, height=40, corner_radius=8,
                      command=self.handle_reg).pack(pady=10)

        f_f = ctk.CTkFrame(self, fg_color="transparent")
        f_f.pack(pady=10)
        ctk.CTkLabel(f_f, text="Already have an account? ").pack(side="left")
        link = ctk.CTkLabel(f_f, text="Log in", font=("Arial", 11, "bold"), text_color=BARANG_BLUE, cursor="hand2")
        link.pack(side="left")
        link.bind("<Button-1>", lambda e: controller.show_frame("LoginScreen"))

    def handle_reg(self):
        role = self.controller.user_role.get()
        if role == "Gig Seeker": self.controller.show_frame("DashboardScreen")
        else: self.controller.show_frame("AdminScreen")

    def toggle_eye(self, entry):
        if entry.cget("show") == "*": entry.configure(show="")
        else: entry.configure(show="*")

class DashboardScreen(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent, fg_color="#F2F2F2", corner_radius=0)
        self.controller = controller
        
        self.header = ctk.CTkFrame(self, fg_color=BARANG_BLUE, height=60, corner_radius=0)
        self.header.pack(fill="x")
        ctk.CTkLabel(self.header, text="BARANGGIG", font=("Arial", 20, "bold"), text_color=WHITE).pack(side="left", padx=20)
        ctk.CTkLabel(self.header, text="👤", font=("Arial", 24), text_color=WHITE).pack(side="right", padx=20)

        ctk.CTkLabel(self, text="Magandang Araw, KaBARANGAY!", font=("Arial", 18, "bold"), text_color=BARANG_BLUE, anchor="w").pack(fill="x", padx=20, pady=(20, 0))
        ctk.CTkLabel(self, text="Available Jobs :", font=("Arial", 16, "bold"), text_color=BARANG_BLUE, anchor="w").pack(fill="x", padx=20, pady=(10, 5))

        self.scroll_frame = ctk.CTkScrollableFrame(self, fg_color="transparent", corner_radius=0)
        self.scroll_frame.pack(fill="both", expand=True, padx=10)

        gigs = [
            {"title": "Makati Internship Program", "pay": "(P500 per day)", "loc": "Brgy. Tejeros Makati City", "date": "March 15, 2026", "desc": "Office-based training in Makati LGUs or partner firms for students and grads."},
            {"title": "T.U.P.A.D Program", "pay": "(P500 per day)", "loc": "Brgy. Santa Cruz Makati City", "date": "April 29, 2026", "desc": "Short-term emergency employment (cleaning/social service) for displaced workers."},
            {"title": "TESDA Program", "pay": "(P500 per day)", "loc": "Brgy. Singkamas Makati City", "date": "May 9, 2026", "desc": "Technical-vocational training (NC II) for skills like Cookery."},
            {"title": "RESTOgig Program", "pay": "(P500 per day)", "loc": "Brgy. Bel-Air Makati City", "date": "June 21, 2026", "desc": "Short-term gig work in the food industry."}
        ]

        for gig in gigs:
            card = ctk.CTkFrame(self.scroll_frame, fg_color=WHITE, corner_radius=15, border_color="#D0D0D0", border_width=1)
            card.pack(fill="x", pady=10, padx=5)
            
            top = ctk.CTkFrame(card, fg_color="transparent")
            top.pack(fill="x", padx=15, pady=10)
            ctk.CTkLabel(top, text=gig["title"], font=("Arial", 14, "bold"), text_color=BARANG_BLUE).pack(anchor="w")
            ctk.CTkLabel(top, text=gig["pay"], font=("Arial", 12, "bold"), text_color=GIG_ORANGE).pack(anchor="w")
            ctk.CTkLabel(top, text=gig["loc"], font=("Arial", 10), text_color=BARANG_BLUE).pack(anchor="w")
            ctk.CTkLabel(top, text="📅", font=("Arial", 25), text_color=GIG_ORANGE).place(relx=1.0, rely=0.3, anchor="e")

            bot = ctk.CTkFrame(card, fg_color=BARANG_BLUE, corner_radius=10)
            bot.pack(fill="both", expand=True, padx=2, pady=2)
            ctk.CTkLabel(bot, text=f"Desc: {gig['desc']}", font=("Arial", 10), text_color=WHITE, wraplength=300).pack(padx=10, pady=5)
            ctk.CTkButton(bot, text="Apply Now!", fg_color=GIG_ORANGE, width=100, height=30, corner_radius=15,
                          command=lambda: controller.show_frame("ApplyDetailScreen")).pack(side="right", padx=15, pady=10)

class ApplyDetailScreen(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent, fg_color=WHITE, corner_radius=0)
        self.header = ctk.CTkFrame(self, fg_color=BARANG_BLUE, height=60, corner_radius=0)
        self.header.pack(fill="x")
        ctk.CTkButton(self.header, text="⬅", fg_color="transparent", text_color=WHITE, width=30,
                      command=lambda: controller.show_frame("DashboardScreen")).pack(side="left", padx=5)
        ctk.CTkLabel(self.header, text="BARANGGIG", font=("Arial", 20, "bold"), text_color=WHITE).pack(side="left")
        
        summary_f = ctk.CTkFrame(self, fg_color=WHITE, height=120)
        summary_f.pack(fill="x", pady=20, padx=20)
        ctk.CTkLabel(summary_f, text="Makati Internship Program", font=("Arial", 22, "bold"), text_color=BARANG_BLUE).pack(anchor="w")
        ctk.CTkLabel(summary_f, text="(₱500 per day)", font=("Arial", 16, "bold"), text_color=GIG_ORANGE).pack(anchor="w")
        ctk.CTkLabel(summary_f, text="📅", font=("Arial", 40), text_color=GIG_ORANGE).place(relx=1.0, rely=0.5, anchor="e")

        content_f = ctk.CTkFrame(self, fg_color=BARANG_BLUE, corner_radius=20)
        content_f.pack(fill="both", expand=True, padx=0, pady=0)
        ctk.CTkLabel(content_f, text="Description : Pro-internship program...", font=("Arial", 12), text_color=WHITE, wraplength=340).pack(padx=25, pady=30)
        ctk.CTkButton(content_f, text="Apply", fg_color=GIG_ORANGE, font=("Arial", 20, "bold"), width=200, height=50).pack(pady=40)

class AdminScreen(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent, fg_color="#F2F2F2", corner_radius=0)
        self.controller = controller

        # 1. Header (Same as Seeker)
        self.header = ctk.CTkFrame(self, fg_color=BARANG_BLUE, height=60, corner_radius=0)
        self.header.pack(fill="x")
        ctk.CTkLabel(self.header, text="BARANG", font=("Arial", 20, "bold"), text_color=WHITE).pack(side="left", padx=(20,0))
        ctk.CTkLabel(self.header, text="GIG", font=("Arial", 20, "bold"), text_color=GIG_ORANGE).pack(side="left")
        ctk.CTkLabel(self.header, text="👤", font=("Arial", 24), text_color=WHITE).pack(side="right", padx=20)

        # 2. Greetings
        ctk.CTkLabel(self, text="Magandang Araw, (Business Name)!", font=("Arial", 20, "bold"), text_color=BARANG_BLUE, anchor="w").pack(fill="x", padx=20, pady=(20, 0))
        ctk.CTkLabel(self, text="Heto ang iyong mga active gig requests!", font=("Arial", 12), text_color="gray", anchor="w").pack(fill="x", padx=20)

        # 3. Scrollable Area for Gigs
        self.scroll = ctk.CTkScrollableFrame(self, fg_color="transparent")
        self.scroll.pack(fill="both", expand=True, padx=10, pady=10)

        admin_gigs = [
            {"title": "Gig Title", "pay": "(₱500 per day)", "status": "FILLED", "color": "#28a745"},
            {"title": "Gig Title", "pay": "(₱500 per day)", "status": "Waiting...", "color": "#6c757d"},
            {"title": "Gig Title", "pay": "(₱500 per day)", "status": "Waiting...", "color": "#6c757d"}
        ]

        for gig in admin_gigs:
            self.create_admin_card(gig)

        # 4. FLOATING ACTION BUTTON (+ ADD GIG)
        self.add_btn = ctk.CTkButton(self, text="+ ADD GIG", fg_color=GIG_ORANGE, hover_color="#E67600",
                                     font=("Arial", 16, "bold"), width=150, height=50, corner_radius=25)
        self.add_btn.place(relx=0.95, rely=0.95, anchor="se")

        # Logout Button (Lower left)
        ctk.CTkButton(self, text="Logout", width=80, fg_color="gray", command=lambda: controller.show_frame("WelcomeScreen")).place(relx=0.05, rely=0.95, anchor="sw")

    def create_admin_card(self, gig):
        card = ctk.CTkFrame(self.scroll, fg_color=WHITE, corner_radius=15, border_width=1, border_color="#D0D0D0")
        card.pack(fill="x", pady=10, padx=5)

        # Top Part
        top = ctk.CTkFrame(card, fg_color="transparent")
        top.pack(fill="x", padx=15, pady=10)
        ctk.CTkLabel(top, text=gig["title"], font=("Arial", 18, "bold"), text_color=BARANG_BLUE).pack(side="left")
        ctk.CTkLabel(top, text=gig["pay"], font=("Arial", 12, "bold"), text_color=GIG_ORANGE).pack(side="left", padx=5)
        ctk.CTkLabel(top, text=gig["status"], font=("Arial", 11, "bold"), text_color=gig["color"]).pack(side="right")

        # Blue Detail Part
        bot = ctk.CTkFrame(card, fg_color=BARANG_BLUE, corner_radius=10)
        bot.pack(fill="x", padx=2, pady=2)
        ctk.CTkLabel(bot, text="Description: Lorem ipsum dolor sit amet, consectetur adipiscing elit...", 
                     text_color=WHITE, font=("Arial", 10), wraplength=340, justify="left").pack(padx=15, pady=10)

        # Action Row
        actions = ctk.CTkFrame(bot, fg_color="transparent")
        actions.pack(fill="x", padx=15, pady=(0, 10))
        ctk.CTkLabel(actions, text="Date Posted:", font=("Arial", 9), text_color=WHITE).pack(side="left")
        
        if gig["status"] == "FILLED":
            ctk.CTkLabel(actions, text="Show Applicant Info", font=("Arial", 10, "underline"), text_color=WHITE, cursor="hand2").pack(side="right")
        else:
            ctk.CTkLabel(actions, text="🗑", font=("Arial", 14), text_color=WHITE, cursor="hand2").pack(side="right", padx=5)
            ctk.CTkLabel(actions, text="Edit", font=("Arial", 10, "underline"), text_color=WHITE, cursor="hand2").pack(side="right")
            

if _name_ == "_main_":
    app = BarangGigApp()
    app.mainloop() 
