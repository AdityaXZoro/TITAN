from PySide6.QtWidgets import QWidget, QVBoxLayout
from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtWebEngineCore import QWebEnginePage, QWebEngineSettings
from PySide6.QtCore import QUrl
from core.spatial_server import start_spatial_server


class SpatialOSWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        start_spatial_server()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        self.web_view = QWebEngineView()

        # Allow autoplay for audio/video streams without requiring a click first
        settings = self.web_view.settings()
        settings.setAttribute(QWebEngineSettings.WebAttribute.PlaybackRequiresUserGesture, False)

        self.web_view.setUrl(QUrl("http://localhost:8080/index.html"))

        # Automatically grant camera permission requests
        self.web_view.page().featurePermissionRequested.connect(self._handle_permission)

        layout.addWidget(self.web_view)

    def _handle_permission(self, security_origin, feature):
        if feature == QWebEnginePage.Feature.MediaVideoCapture:
            self.web_view.page().setFeaturePermission(
                security_origin,
                feature,
                QWebEnginePage.PermissionPolicy.PermissionGrantedByUser
            )