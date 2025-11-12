class InternalBaseException(Exception):
    def __init__(self, message="Internal server error", status_code=500, log_message="Internal server error"):
        super().__init__(message)
        self.message = message
        self.log_message = log_message
        self.status_code = status_code

class MissingRequiredFieldsException(InternalBaseException):
    message = "缺少必要的欄位"
    log_message = "Missing required fields"
    status_code = 400

    def __init__(self, message=None, **kwargs):
        _message = f'{self.message}'
        _log_message = f'{self.log_message}, {message}' if message else self.log_message
        super().__init__(_message, self.status_code, _log_message, **kwargs)

class InvalidFieldsException(InternalBaseException):
    message = "欄位格式錯誤"
    log_message = "Invalid fields"
    status_code = 400

    def __init__(self, message=None, **kwargs):
        _message = f'{self.message}'
        _log_message = f'{self.log_message}, {message}' if message else self.log_message
        super().__init__(_message, self.status_code, _log_message, **kwargs)

class BadGatewayException(InternalBaseException):
    message = "Bad gateway"
    log_message = "Bad gateway"
    status_code = 502

    def __init__(self, message=None, **kwargs):
        _message = f'{self.message}'
        _log_message = f'{self.log_message}, {message}' if message else self.log_message
        super().__init__(_message, self.status_code, _log_message, **kwargs)

class GatewayTimeoutException(InternalBaseException):
    message = "Gateway timeout"
    log_message = "Gateway timeout"
    status_code = 504

    def __init__(self, message=None, **kwargs):
        _message = f'{self.message}'
        _log_message = f'{self.log_message}, {message}' if message else self.log_message
        super().__init__(_message, self.status_code, _log_message, **kwargs)

class ExternalServiceErrorException(InternalBaseException):
    message = "External service error"
    log_message = "External service error"
    status_code = 502

    def __init__(self, message=None, **kwargs):
        _message = f'{self.message}'
        _log_message = f'{self.log_message}, {message}' if message else self.log_message
        super().__init__(_message, self.status_code, _log_message, **kwargs)

class FileNotExistException(InternalBaseException):
    message = "檔案不存在"
    log_message = "File does not exist"
    status_code = 404

    def __init__(self, message=None, **kwargs):
        _message = f'{self.message}'
        _log_message = f'{self.log_message}, {message}' if message else self.log_message
        super().__init__(_message, self.status_code, _log_message, **kwargs)

class DownloadEmptyDataException(InternalBaseException):
    message = "此搜尋條件查無資料可下載"
    status_code = 403
    log_message = "Download empty data"

    def __init__(self, message=None, **kwargs):
        _message = f'{self.message}'
        _log_message = f'{self.log_message}, {message}' if message else self.log_message
        super().__init__(_message, self.status_code, _log_message, **kwargs)