import logging
from datetime import datetime

class LoggerObserver:
    def __init__(self, request=None, session_key=None):
        self.request = request
        self.session_key = (
            session_key or
            getattr(getattr(request, "session", None), "session_key", "no-session")
        )
        self.logger = logging.getLogger("LoggerObserver")
        self.logger.setLevel(logging.DEBUG)

        # Solo agregar handler si no existe
        if not self.logger.handlers:
            handler = logging.StreamHandler()
            formatter = logging.Formatter('%(asctime)s [%(levelname)s] %(name)s: %(message)s')
            handler.setFormatter(formatter)
            self.logger.addHandler(handler)

    def add_logger(self, logger_name, action, message_or_level="info", request=None):
        """
        Simula el método .add_logger() del sistema anterior
        - logger_name: Módulo o parte del sistema (ej: 'channel_validator')
        - action: Acción realizada (ej: 'init', 'error', 'success')
        - message_or_level: puede ser un string del mensaje o directamente un nivel de log
        - request: objeto request (opcional)
        """

        log_context = {
            "logger": logger_name,
            "action": action,
            "session": self.session_key,
            "timestamp": datetime.utcnow().isoformat(),
        }

        if isinstance(message_or_level, str) and message_or_level.lower() in {"info", "error", "debug", "warning"}:
            level = message_or_level.lower()
            message = action
        else:
            level = "info"
            message = message_or_level

        if request:
            log_context["path"] = getattr(request, "path", None)
            log_context["method"] = getattr(request, "method", None)
            log_context["user"] = getattr(getattr(request, "user", None), "username", None)

        full_message = f"{log_context} | {message}"

        # Enviar al log
        if level == "info":
            self.logger.info(full_message)
        elif level == "error":
            self.logger.error(full_message)
        elif level == "debug":
            self.logger.debug(full_message)
        elif level == "warning":
            self.logger.warning(full_message)
        else:
            self.logger.info(full_message)