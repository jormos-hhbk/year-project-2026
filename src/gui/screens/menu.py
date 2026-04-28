import sys
import sqlite3

from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton,
    QLineEdit, QGraphicsDropShadowEffect,
    QStackedWidget
)

from PySide6.QtGui import QColor, QPainter, QPen, QPixmap
from PySide6.QtCore import Qt


# =====================================================
# DATABASE
# =====================================================

def init_db():
    conn = sqlite3.connect("users.db")
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT
        )
    """)

    conn.commit()
    conn.close()


# =====================================================
# APP
# =====================================================

app = QApplication(sys.argv)

PIXEL = "Press Start 2P"
TITLE = "Orbitron"
current_user = "?"


# =====================================================
# COLORS 
# =====================================================

C1 = "#66F2FF"
C2 = "#1E6BFF"
C3 = "#5CD2DF"
C4 = "#7A2BFF"
C5 = "#D100FF"
C6 = "#F255D2"
C7 = "#FA84FD"
C8 = "#2FF7FC"
C9 = "#01DDFC"


# =====================================================
# GLOW
# =====================================================

def glow(widget, color, blur=60):
    fx = QGraphicsDropShadowEffect(widget)
    fx.setOffset(0, 0)
    fx.setBlurRadius(blur)

    c = QColor(color)
    c.setAlpha(255)

    fx.setColor(c)
    widget.setGraphicsEffect(fx)


# =====================================================
# BUTTON STYLE
# =====================================================

def style_btn(btn, c1, c2):
    btn.setStyleSheet(f"""
        QPushButton {{
            color:white;
            border:2px solid {c1};
            font-size:13px;
            font-family:{PIXEL};
            font-weight:bold;
            background:qlineargradient(
                x1:0,y1:0,x2:1,y2:0,
                stop:0 {c1},
                stop:1 {c2}
            );
        }}

        QPushButton:hover {{
            border:2px solid white;
            background:qlineargradient(
                x1:0,y1:0,x2:1,y2:0,
                stop:0 {C4},
                stop:1 {C5}
            );
        }}
    """)


# =====================================================
# PAGE
# =====================================================

class Page(QWidget):
    def __init__(self):
        super().__init__()
        self.setFixedSize(1081, 1018)

    def paintEvent(self, event):
        p = QPainter(self)

        p.fillRect(self.rect(), QColor("#040014"))

        p.setPen(Qt.NoPen)

        p.setBrush(QColor(102, 242, 255, 35))
        p.drawEllipse(-250, -50, 650, 650)

        p.setBrush(QColor(209, 0, 255, 30))
        p.drawEllipse(700, 120, 500, 700)

        p.setBrush(QColor(47, 247, 252, 18))
        p.drawEllipse(360, 470, 340, 340)

        pen = QPen(QColor("#0b3a55"))
        pen.setWidth(1)
        p.setPen(pen)

        for x in range(0, self.width(), 18):
            p.drawLine(x, 0, x, self.height())

        for y in range(0, self.height(), 18):
            p.drawLine(0, y, self.width(), y)


# =====================================================
# HELPERS
# =====================================================

def top_line(parent):
    line = QLabel(parent)
    line.setGeometry(0, 96, 1081, 4)
    line.setStyleSheet(f"background:{C8};")
    glow(line, C8, 35)


def user_btn(parent):
    btn = QPushButton(f"USER: {current_user}", parent)
    btn.setGeometry(860, 20, 190, 52)
    style_btn(btn, C4, C5)
    glow(btn, C5, 70)


def back_btn(parent, func):
    btn = QPushButton("← BACK", parent)
    btn.setGeometry(20, 20, 140, 52)
    style_btn(btn, C4, C5)
    glow(btn, C5, 70)
    btn.clicked.connect(func)


def logos(parent):
    left = QLabel(parent)
    left.setGeometry(300, 130, 180, 180)

    pix1 = QPixmap("src/gui/assets/HHBK_LOGO_1.png").scaled(
        180, 180, Qt.KeepAspectRatio, Qt.SmoothTransformation
    )
    left.setPixmap(pix1)
    glow(left, C8, 120)

    right = QLabel(parent)
    right.setGeometry(610, 130, 180, 180)

    pix2 = QPixmap("src/gui/assets/JORMOS.png").scaled(
        180, 180, Qt.KeepAspectRatio, Qt.SmoothTransformation
    )
    right.setPixmap(pix2)
    glow(right, C5, 120)


def titles(parent):
    title = QLabel("STRATEGIC GAMES", parent)
    title.setGeometry(220, 355, 640, 50)
    title.setAlignment(Qt.AlignCenter)

    title.setStyleSheet(f"""
        color:{C7};
        font-size:34px;
        font-family:{TITLE};
        font-weight:900;
        background:transparent;
    """)
    glow(title, C2, 45)

    sub = QLabel("DENKEN. SPIELEN. GEWINNEN", parent)
    sub.setGeometry(180, 415, 720, 30)
    sub.setAlignment(Qt.AlignCenter)

    sub.setStyleSheet(f"""
        color:{C1};
        font-size:12px;
        font-family:{PIXEL};
        background:transparent;
    """)
    glow(sub, C1, 30)


# =====================================================
# STACK
# =====================================================

stack = QStackedWidget()
stack.setFixedSize(1081, 1018)
stack.setWindowTitle("JORMOS Strategic Games")


def go_main():
    stack.setCurrentWidget(main_page)

def go_play():
    stack.setCurrentWidget(play_page)

def go_login():
    stack.setCurrentWidget(login_page)

def go_register():
    stack.setCurrentWidget(register_page)


# =====================================================
# MAIN PAGE
# =====================================================

main_page = Page()

user_btn(main_page)
logos(main_page)
titles(main_page)

btn_start = QPushButton("▸ START GAME ◂", main_page)
btn_start.setGeometry(330, 560, 420, 52)
style_btn(btn_start, C1, C9)
glow(btn_start, C1, 80)
btn_start.clicked.connect(go_play)

btn_lb = QPushButton("★ LEADERBOARD ★", main_page)
btn_lb.setGeometry(330, 640, 420, 52)
style_btn(btn_lb, C2, C9)
glow(btn_lb, C2, 80)

btn_exit = QPushButton("✕ EXIT ✕", main_page)
btn_exit.setGeometry(330, 720, 420, 52)
style_btn(btn_exit, C6, C5)
glow(btn_exit, C6, 80)
btn_exit.clicked.connect(stack.close)


# =====================================================
# PLAY PAGE
# =====================================================

play_page = Page()

top_line(play_page)
back_btn(play_page, go_main)
user_btn(play_page)
logos(play_page)
titles(play_page)

btn_login = QPushButton("⚡ LOGIN / REGISTER ⚡", play_page)
btn_login.setGeometry(330, 560, 420, 52)
style_btn(btn_login, C1, C2)
glow(btn_login, C5, 80)
btn_login.clicked.connect(go_login)

btn_guest = QPushButton("◆ PLAY AS GUEST ◆", play_page)
btn_guest.setGeometry(330, 640, 420, 52)
style_btn(btn_guest, C5, C6)
glow(btn_guest, C7, 80)


# =====================================================
# LOGIN PAGE
# =====================================================

login_page = Page()

top_line(login_page)
back_btn(login_page, go_play)
user_btn(login_page)

box = QLabel(login_page)
box.setGeometry(360, 280, 360, 430)
box.setStyleSheet(f"""
background:#000000;
border:2px solid {C5};
""")
glow(box, C5, 70)

title_login = QLabel("★ WELCOME BACK ★", login_page)
title_login.setGeometry(390, 330, 300, 30)
title_login.setAlignment(Qt.AlignCenter)
title_login.setStyleSheet(f"""
color:{C7};
font-size:18px;
font-family:{TITLE};
font-weight:bold;
background:transparent;
""")
glow(title_login, C7, 35)

sub_login = QLabel("LOGIN TO CONTINUE", login_page)
sub_login.setGeometry(420, 370, 240, 20)
sub_login.setAlignment(Qt.AlignCenter)
sub_login.setStyleSheet(f"""
color:{C1};
font-size:8px;
font-family:{PIXEL};
background:transparent;
""")

user = QLineEdit(login_page)
user.setGeometry(385, 455, 310, 42)
user.setPlaceholderText("ENTER USERNAME")

pw = QLineEdit(login_page)
pw.setGeometry(385, 540, 310, 42)
pw.setPlaceholderText("ENTER PASSWORD")

for field in [user, pw]:
    field.setStyleSheet(f"""
        QLineEdit {{
            background:#050505;
            border:2px solid {C8};
            color:white;
            padding-left:10px;
            font-size:10px;
            font-family:{PIXEL};
        }}
    """)
    glow(field, C8, 30)

btn_go = QPushButton("▸ LOGIN", login_page)
btn_go.setGeometry(385, 610, 310, 52)
style_btn(btn_go, C1, C9)
glow(btn_go, C1, 70)

link = QPushButton("NO ACCOUNT? SIGN UP", login_page)
link.setGeometry(425, 742, 240, 30)
link.setStyleSheet(f"""
QPushButton {{
color:{C1};
background:transparent;
border:none;
font-family:{PIXEL};
font-size:9px;
}}
""")
link.clicked.connect(go_register)


# =====================================================
# REGISTER PAGE
# =====================================================

register_page = Page()

top_line(register_page)
back_btn(register_page, go_login)
user_btn(register_page)

box2 = QLabel(register_page)
box2.setGeometry(360, 280, 360, 430)
box2.setStyleSheet(f"""
background:#000000;
border:2px solid {C5};
""")
glow(box2, C5, 70)

title_reg = QLabel("★ CREATE ACCOUNT ★", register_page)
title_reg.setGeometry(390, 330, 300, 30)
title_reg.setAlignment(Qt.AlignCenter)
title_reg.setStyleSheet(f"""
color:{C7};
font-size:18px;
font-family:{TITLE};
font-weight:bold;
background:transparent;
""")

sub_reg = QLabel("SIGN UP TO TRACK PROGRESS", register_page)
sub_reg.setGeometry(390, 370, 300, 20)
sub_reg.setAlignment(Qt.AlignCenter)
sub_reg.setStyleSheet(f"""
color:{C1};
font-size:8px;
font-family:{PIXEL};
background:transparent;
""")

reg_user = QLineEdit(register_page)
reg_user.setGeometry(385, 455, 310, 42)
reg_user.setPlaceholderText("ENTER USERNAME")

reg_pw = QLineEdit(register_page)
reg_pw.setGeometry(385, 540, 310, 42)
reg_pw.setPlaceholderText("ENTER PASSWORD")

for field in [reg_user, reg_pw]:
    field.setStyleSheet(f"""
        QLineEdit {{
            background:#050505;
            border:2px solid {C8};
            color:white;
            padding-left:10px;
            font-size:10px;
            font-family:{PIXEL};
        }}
    """)
    glow(field, C8, 30)

btn_signup = QPushButton("✓ SIGN UP", register_page)
btn_signup.setGeometry(385, 610, 310, 52)
style_btn(btn_signup, C4, C5)
glow(btn_signup, C5, 70)

back_login = QPushButton("ALREADY HAVE ACCOUNT?", register_page)
back_login.setGeometry(405, 742, 270, 30)
back_login.setStyleSheet(f"""
QPushButton {{
color:{C1};
background:transparent;
border:none;
font-family:{PIXEL};
font-size:9px;
}}
""")
back_login.clicked.connect(go_login)


# =====================================================
# START
# =====================================================

stack.addWidget(main_page)
stack.addWidget(play_page)
stack.addWidget(login_page)
stack.addWidget(register_page)

init_db()
stack.show()

sys.exit(app.exec())