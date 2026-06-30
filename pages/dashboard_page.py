from PySide6.QtCore import (
    Qt,
    QUrl,
    QTime,
    QTimer,
    QSize,
)

from PySide6.QtGui import (
    QDesktopServices,
    QPixmap,
)

from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QFrame,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QScrollArea,
)

from pathlib import Path

from components.sidebar import Sidebar
from components.activation_overlay import ActivationOverlay
from components.license_manager import LicenseManager
from components.feedback_dialog import FeedbackDialog

from core.dashboard_worker import DashboardWorker
from core.banner_cache import BannerCache


class DashboardPage(QWidget):

    def __init__(self):

        super().__init__()
        
        self.license_key = ""
        
        self.download_url = ""

        # =====================================
        # Runtime
        # =====================================

        self.worker = None

        self.banner_timer = QTimer(self)

        self.banner_index = 0

        self.banner_link = ""

        self.banner_items = []

        # =====================================
        # UI
        # =====================================

        self.setup_ui()

        self.activation = ActivationOverlay(self)

        self.license_manager = LicenseManager(self)

        self.feedback_dialog = FeedbackDialog(self)

        self.build_header()

        self.build_banner()

        self.build_content()

    # ==========================================================
    # UI
    # ==========================================================

    def setup_ui(self):

        self.setObjectName("Dashboard")

        self.setStyleSheet("""

        #Dashboard{
            background:#0B0D11;
        }

        QScrollArea{
            background:transparent;
            border:none;
        }

        QScrollArea > QWidget > QWidget{
            background:transparent;
        }

        QLabel{
            background:transparent;
            color:#F5F7FA;
        }

        QFrame{
            background:#171A1F;
            border:none;
            border-radius:20px;
        }
        
        QFrame#HeroBanner{
            background:qlineargradient(
                x1:0,y1:0,
                x2:1,y2:1,
                stop:0 #1B2029,
                stop:1 #151920
            );
            border:1px solid rgba(255,255,255,.05);
            border-radius:24px;
        }

        QPushButton{
            background:#20242C;
            color:white;
            border:none;
            border-radius:20px;
            padding:10px 18px;
            font-size:13px;
            font-weight:600;
        }

        QPushButton:hover{
            background:#2A303A;
        }

        QPushButton:pressed{
            background:#353C48;
        }

        """)

        root = QHBoxLayout(self)
        root.setContentsMargins(0,0,0,0)
        root.setSpacing(0)

        # Sidebar
        self.sidebar = Sidebar()
        root.addWidget(self.sidebar)

        # Scroll
        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        root.addWidget(self.scroll)

        self.container = QWidget()
        self.scroll.setWidget(self.container)

        self.main_layout = QVBoxLayout(self.container)
        self.main_layout.setContentsMargins(32,28,32,28)
        self.main_layout.setSpacing(18)
    
    def gold_button(self, button):

        button.setStyleSheet("""

    QPushButton{
        background:#F0BC3A;
        color:black;
        border:none;
        border-radius:20px;
        font-size:13px;
        font-weight:700;
    }

    QPushButton:hover{
        background:#FFD35A;
    }

    QPushButton:pressed{
        background:#E5B126;
    }

    """)

    # ==========================================================
    # Greeting
    # ==========================================================

    def greeting(self):

        hour = QTime.currentTime().hour()

        if 5 <= hour < 11:
            return "Good Morning"

        if 11 <= hour < 15:
            return "Good Afternoon"

        if 15 <= hour < 18:
            return "Good Evening"

        return "Good Night"

    # ==========================================================
    # Header
    # ==========================================================

    def build_header(self):

        self.header = QFrame()
        self.header.setObjectName("HeaderCard")
        self.header.setFixedHeight(92)

        layout = QHBoxLayout(self.header)

        layout.setContentsMargins(0, 0, 0, 0)

        layout.setSpacing(0)

        # =====================================
        # LEFT
        # =====================================

        left = QVBoxLayout()

        left.setSpacing(4)

        self.title = QLabel(
            f"{self.greeting()} 👋"
        )
        self.title.setStyleSheet("""

        font-size:34px;

        font-weight:700;

        color:#FFFFFF;

        letter-spacing:0.5px;

        """)

        left.addWidget(self.title)

        self.subtitle = QLabel(
            "Welcome back to TubeFactory Pro."
        )

        self.subtitle.setStyleSheet("""

        font-size:14px;

        color:#98A2AE;

        padding-top:2px;

        """)

        left.addWidget(self.subtitle)

        layout.addLayout(left)

        layout.addStretch()

        # =====================================
        # VERSION BADGE
        # =====================================

        self.version_badge = QLabel("v1.0.0")

        self.version_badge.setAlignment(Qt.AlignCenter)

        self.version_badge.setFixedSize(74,30)

        self.version_badge.setStyleSheet("""

        background:#171A1F;

        border:none;

        border-radius:15px;

        padding-left:10px;

        padding-right:10px;

        color:#F0BC3A;

        font-size:12px;

        font-weight:700;

        """)

        layout.addWidget(self.version_badge)

        self.main_layout.addWidget(self.header)
        
        self.main_layout.addSpacing(12)
        
    # ==========================================================
    # HERO BANNER
    # ==========================================================

    def build_banner(self):

        self.banner = QFrame()
        self.banner.setObjectName("HeroBanner")
        self.banner.setFixedHeight(250)

        layout = QHBoxLayout(self.banner)
        layout.setContentsMargins(32, 26, 32, 26)
        layout.setSpacing(24)

        # ==========================
        # LEFT
        # ==========================

        left = QVBoxLayout()
        left.setSpacing(10)

        hero = QLabel("Create.\nAutomate.\n\nGrow Your Channel.")
        hero.setStyleSheet("""
        font-size:30px;
        font-weight:800;
        color:white;
        line-height:1.2;
        """)

        left.addWidget(hero)

        desc = QLabel(
            "Automate your YouTube workflow with AI,\nExcel and powerful productivity tools."
        )
        desc.setStyleSheet("""
        font-size:14px;
        color:#A5ACB8;
        """)

        left.addWidget(desc)

        left.addStretch()

        self.learn_button = QPushButton("✨ Explore Now")
        self.learn_button.setFixedHeight(44)
        self.gold_button(self.learn_button)
        self.learn_button.clicked.connect(self.open_banner)

        left.addWidget(self.learn_button)

        layout.addLayout(left, 1)

        # ==========================
        # RIGHT
        # ==========================

        self.banner_image = QLabel()
        self.banner_image.setFixedHeight(180)
        self.banner_image.setAlignment(Qt.AlignCenter)
        self.banner_image.setMinimumWidth(360)
        self.banner_image.setStyleSheet("""
        background:transparent;
        border:none;
        """)

        layout.addWidget(self.banner_image, 1)
        
        # =====================================
        # Bottom Bar
        # =====================================

        self.main_layout.addWidget(
            self.banner
        )

        # =====================================
        # Demo Banner
        # =====================================

        self.banner_items = [

            {

                "image":"assets/default_banner.webp",

                "url":"https://lumintusuite.com"

            },

            {

                "image":"assets/default_banner.webp",

                "url":"https://lumintusuite.com"

            },

            {

                "image":"assets/default_banner.webp",

                "url":"https://lumintusuite.com"

            }

        ]

        QTimer.singleShot(
            200,
            lambda: self.show_banner(0)
        )

        self.banner_timer.timeout.connect(
            self.next_banner
        )

        if len(self.banner_items) > 1:
            self.banner_timer.start(5000)
        else:
            self.banner_timer.stop()

    # ==========================================================
    # SHOW BANNER
    # ==========================================================

    def show_banner(self, index):

        if not self.banner_items:
            return

        self.banner_index = index

        banner = self.banner_items[index]

        self.banner_link = banner.get("url", "")

        image_path = BannerCache().image_path()

        pix = QPixmap(image_path)

        if pix.isNull():
            self.banner_image.setText("Banner")
            return

        self.banner_image.clear()

        self.banner_image.setPixmap(

            pix.scaled(

                self.banner_image.size(),

                Qt.KeepAspectRatio,

                Qt.SmoothTransformation

            )

        )

    # ==========================================================
    # NEXT BANNER
    # ==========================================================

    def next_banner(self):

        if not self.banner_items:
            return

        index = self.banner_index + 1

        if index >= len(self.banner_items):

            index = 0

        self.show_banner(index)

    # ==========================================================
    # OPEN BANNER
    # ==========================================================

    def open_banner(self):

        if not self.banner_link:
            return

        QDesktopServices.openUrl(
            QUrl(self.banner_link)
        )
        
    def resizeEvent(self, event):
        super().resizeEvent(event)
        
    # ==========================================================
    # CONTENT
    # ==========================================================

    def build_content(self):

        self.content = QWidget()

        self.main_layout.addWidget(self.content)

        row = QHBoxLayout(self.content)

        row.setContentsMargins(0,0,0,0)

        row.setSpacing(22)

        self.build_license_card(row)

        self.build_feedback_card(row)

        self.build_update_card(row)
        
        self.gold_button(self.manage_license)
        
        self.gold_button(self.feedback_button)
        
        self.gold_button(self.update_button)

    # ==========================================================
    # LICENSE CARD
    # ==========================================================

    def build_license_card(self, parent):

        card = QFrame()

        card.setObjectName("Surface")

        card.setFixedHeight(210)

        parent.addWidget(card, 1)

        layout = QVBoxLayout(card)

        layout.setContentsMargins(24, 22, 24, 22)

        layout.setSpacing(10)

        # =====================================
        # Title
        # =====================================

        title = QLabel("🛡 License")

        title.setStyleSheet("""

    font-size:20px;
    font-weight:700;
    color:white;

    """)

        layout.addWidget(title)

        # =====================================
        # Status Badge
        # =====================================

        self.license_status = QLabel("🟢 ACTIVE")

        self.license_status.setStyleSheet("""

    color:#57D66A;
    font-size:13px;
    font-weight:700;

    """)

        layout.addWidget(self.license_status)

        # =====================================
        # License Type
        # =====================================

        self.license_type = QLabel("Lifetime License")

        self.license_type.setStyleSheet("""

    font-size:22px;
    font-weight:700;
    color:white;

    """)

        layout.addWidget(self.license_type)

        # =====================================
        # Description
        # =====================================

        self.license_desc = QLabel(
            "Thank you for being a TubeFactory Pro member."
        )

        self.license_desc.setWordWrap(True)

        self.license_desc.setStyleSheet("""

    font-size:13px;
    color:#8F98A4;

    """)

        layout.addWidget(self.license_desc)

        layout.addStretch()

        # =====================================
        # Button
        # =====================================

        self.manage_license = QPushButton("⚙ Manage →")

        self.manage_license.setCursor(
            Qt.PointingHandCursor
        )

        self.manage_license.setFixedHeight(40)

        self.manage_license.clicked.connect(
            self.license_manager.show_manager
        )

        layout.addWidget(
            self.manage_license
        )

    # ==========================================================
    # FEEDBACK
    # ==========================================================

    def build_feedback_card(self, parent):

        card = QFrame()

        card.setObjectName("Surface")

        card.setFixedHeight(210)

        parent.addWidget(card, 1)

        layout = QVBoxLayout(card)

        layout.setContentsMargins(
            26,
            24,
            26,
            24
        )

        layout.setSpacing(10)

        # =====================================
        # Title
        # =====================================

        title = QLabel("💬 Kritik & Saran")

        title.setStyleSheet("""

    font-size:20px;
    font-weight:700;
    color:white;

    """)

        layout.addWidget(title)

        # =====================================
        # Description
        # =====================================

        info = QLabel(
            "Help us build a better\nTubeFactory experience."
        )

        info.setWordWrap(True)

        info.setStyleSheet("""

    font-size:13px;
    color:#8F98A4;

    """)

        layout.addWidget(info)

        layout.addStretch()

        # =====================================
        # Button
        # =====================================

        self.feedback_button = QPushButton(
            "✈ Send Feedback →"
        )

        self.feedback_button.setCursor(
            Qt.PointingHandCursor
        )

        self.feedback_button.setFixedHeight(40)

        self.feedback_button.clicked.connect(
            self.feedback_dialog.show
        )

        layout.addWidget(
            self.feedback_button
        )

    # ==========================================================
    # LAST UPDATE
    # ==========================================================

    def build_update_card(self, parent):

        card = QFrame()

        card.setObjectName("Surface")

        card.setFixedHeight(210)

        parent.addWidget(card, 1)

        layout = QVBoxLayout(card)

        layout.setContentsMargins(24, 22, 24, 22)

        layout.setSpacing(10)

        title = QLabel("📢 Last Update")

        title.setStyleSheet("""

    font-size:20px;
    font-weight:700;

    """)

        layout.addWidget(title)

        self.version_text = QLabel("1.0.0")

        self.version_text.setStyleSheet("""

    font-size:34px;
    font-weight:700;
    color:white;

    """)

        layout.addWidget(self.version_text)

        self.update_label = QLabel(
            "Your application is\nup to date."
        )

        self.update_label.setWordWrap(True)

        self.update_label.setStyleSheet("""

    font-size:13px;
    color:#8F98A4;

    """)

        layout.addWidget(self.update_label)

        layout.addStretch()

        self.update_button = QPushButton("⬇ Update")

        self.update_button.setFixedHeight(40)

        self.update_button.hide()

        layout.addWidget(self.update_button)
        
    # ==========================================================
    # LOAD
    # ==========================================================

    def load_dashboard(self, license_key=None):

        if license_key:
            self.license_key = license_key

        if self.worker:
            return

        if not self.license_key:
            return

        self.worker = DashboardWorker(
            self.license_key
        )

        self.worker.loaded.connect(
            self.dashboard_loaded
        )

        self.worker.failed.connect(
            self.dashboard_failed
        )

        self.worker.finished.connect(
            self.worker.deleteLater
        )

        self.worker.start()

    # ==========================================================
    # DASHBOARD LOADED
    # ==========================================================

    def dashboard_loaded(self,data):

        self.worker = None

        self.set_dashboard_data(data)

    # ==========================================================
    # DASHBOARD FAILED
    # ==========================================================

    def dashboard_failed(self,message):

        self.worker = None

        print(message)

    # ==========================================================
    # SET DATA
    # ==========================================================

    def set_dashboard_data(self, data):

        status = data.get("status", "Active")

        if status.lower() == "active":

            self.license_status.setText("🟢 ACTIVE")

            self.license_status.setStyleSheet("""

        color:#57D66A;
        font-size:13px;
        font-weight:700;

        """)

        else:

            self.license_status.setText("🔴 INACTIVE")

            self.license_status.setStyleSheet("""

        color:#FF6666;
        font-size:13px;
        font-weight:700;

        """)

        license_type = data.get(
            "license_type",
            "Lifetime"
        )

        self.license_type.setText(
            f"{license_type} License"
        )

        # Greeting
        username = data.get("username", "")
        if username:
            self.title.setText(
                f"{self.greeting()} 👋"
            )

            self.subtitle.setText(
                f"Welcome back, {username}."
            )

        # Last Update
        latest = data.get("latest_version", "")
        if latest:
            self.version_text.setText(latest)
        current = data.get("current_version", "")

        if current:
            self.version_badge.setText(
                f"v{current}"
            )
        released = data.get("release_date", "")

        if latest:
            self.update_label.setText(
                f"{latest} • {released}"
            )
        else:
            self.update_label.setText(
                "You're using the latest version."
            )

        # Update Button
        self.download_url = data.get("download_url", "")
        has_update = data.get("has_update", False)

        self.update_button.setVisible(has_update)

        if has_update:

            self.update_button.setText("⬇ Update")

        else:

            self.update_button.hide()

        try:
            self.update_button.clicked.disconnect()
        except Exception:
            pass

        self.update_button.clicked.connect(
            self.start_update
        )

        # Banner
        banners = data.get("banners", [])

        if banners:
            
            cache = BannerCache()

            for banner in banners:
                cache.update(banner)

            self.banner_items = []

            for banner in banners:

                self.banner_items.append({

                    "url": banner.get(
                        "button_url",
                        ""
                    )

                })

            QTimer.singleShot(
                200,
                lambda: self.show_banner(0)
            )

            if len(self.banner_items) > 1:
                self.banner_timer.start(5000)
            else:
                self.banner_timer.stop()

        # License Manager
        self.license_manager.set_data({

            "license_key": self.license_key,

            "user": data.get(
                "username",
                data.get("user", "-")
            ),

            "status": data.get(
                "status",
                "-"
            ),

            "device_name": data.get(
                "device_name",
                data.get(
                    "device",
                    "Windows PC"
                )
            ),

            "type": data.get(
                "license_type",
                data.get(
                    "type",
                    "-"
                )
            ),

            "expired": data.get(
                "expired",
                data.get(
                    "expired_at",
                    "-"
                )
            )

        })

    # ==========================================================
    # REFRESH
    # ==========================================================

    def refresh_dashboard(self):

        if self.license_key:
            self.load_dashboard()

    # ==========================================================
    # SHOW PAGE
    # ==========================================================

    def showEvent(self,event):

        super().showEvent(event)

        if self.license_key:
            self.load_dashboard()
        
    # ==========================================================
    # LICENSE
    # ==========================================================

    def set_license_key(self, license_key):

        self.license_key = license_key

        self.load_dashboard()
        
    # ==========================================================
    # RESET
    # ==========================================================

    def reset_dashboard(self):

        self.banner_timer.stop()

        self.banner_items = []

        self.banner_index = 0
        
        self.download_url = ""

        self.banner_link = ""

        self.banner_image.clear()
        
        self.update_button.hide()

    def reset_dashboard(self):

        self.banner_timer.stop()

        self.banner_items = []

        self.banner_index = 0

        self.download_url = ""

        self.banner_link = ""

        self.banner_image.clear()

        self.update_button.hide()
        
    # ==========================================================
    # SHOW ACTIVATION
    # ==========================================================

    def show_activation(self):

        self.activation.show_overlay()


    # ==========================================================
    # SHOW DASHBOARD
    # ==========================================================

    def show_dashboard(self):

        self.activation.hide_overlay()
        
    # ==========================================================
    # LICENSE STATUS
    # ==========================================================

    def set_license_status(
        self,
        active: bool,
        message: str = ""
    ):

        if active:

            self.license_status.setText(
                "🟢 ACTIVE"
            )

            self.license_status.setStyleSheet("""

    color:#57D66A;
    font-size:13px;
    font-weight:700;

    """)

        else:

            self.license_status.setText(
                "🔴 NOT ACTIVATED"
            )

            self.license_status.setStyleSheet("""

    color:#FF6666;
    font-size:13px;
    font-weight:700;

    """)

        if message:
            self.update_label.setText(message)
    
    # ==========================================================
    # START UPDATE
    # ==========================================================

    def start_update(self):

        if not self.download_url:
            return

        from core.update_manager import UpdateManager

        UpdateManager(
            self.download_url
        ).start()