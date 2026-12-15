# widgets/base.py
from PySide6.QtWidgets import QFrame, QVBoxLayout, QHBoxLayout, QLabel, QWidget
from PySide6.QtCore import Qt, QPoint


class DraggableWidgetContainer(QFrame):
    """The master draggable wrapper canvas providing drag-and-drop mechanics."""

    def __init__(self, title: str, parent: QWidget = None) -> None:
        super().__init__(parent)
        self.setObjectName("draggableWidget")
        self.setFixedSize(280, 140)
        self.drag_start_pos = QPoint()
        self.is_dragging = False

        # Build core framing hierarchy
        self.master_layout = QVBoxLayout(self)
        self.master_layout.setContentsMargins(0, 0, 0, 0)
        self.master_layout.setSpacing(0)

        # Custom Drag Handle Banner Panel
        self.header_frame = QFrame()
        self.header_frame.setObjectName("widgetHeader")
        self.header_frame.setFixedHeight(28)
        header_layout = QHBoxLayout(self.header_frame)
        header_layout.setContentsMargins(12, 0, 12, 0)

        self.title_lbl = QLabel(title.upper())
        self.title_lbl.setObjectName("widgetTitle")
        header_layout.addWidget(self.title_lbl)
        header_layout.addStretch()

        self.master_layout.addWidget(self.header_frame)

        # Central View Content Tray Slot
        self.content_widget = QWidget()
        self.content_layout = QVBoxLayout(self.content_widget)
        self.content_layout.setContentsMargins(15, 12, 15, 12)
        self.master_layout.addWidget(self.content_widget)

    # Physics handling for dragging widgets freely around the container canvas
    def mousePressEvent(self, event) -> None:
        if event.button() == Qt.MouseButton.LeftButton:
            # Check if user clicked the header panel
            if self.header_frame.geometry().contains(event.position().toPoint()):
                self.is_dragging = True
                self.drag_start_pos = event.position().toPoint()
                self.setCursor(Qt.CursorShape.ClosedHandCursor)
                event.accept()

    def mouseMoveEvent(self, event) -> None:
        if self.is_dragging and event.buttons() == Qt.MouseButton.LeftButton:
            new_pos = self.pos() + event.position().toPoint() - self.drag_start_pos

            # Constrain movement boundary strictly inside parent dashboard matrix bounds
            if self.parentWidget():
                p_rect = self.parentWidget().rect()
                new_pos.setX(max(0, min(new_pos.x(), p_rect.width() - self.width())))
                new_pos.setY(max(0, min(new_pos.y(), p_rect.height() - self.height())))

            self.move(new_pos)
            event.accept()

    def mouseReleaseEvent(self, event) -> None:
        if event.button() == Qt.MouseButton.LeftButton:
            self.is_dragging = False
            self.setCursor(Qt.CursorShape.ArrowCursor)
            event.accept()