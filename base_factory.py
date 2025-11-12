import os, dotenv
from datetime import datetime, timedelta, UTC
from abc import ABCMeta, abstractmethod
from functools import lru_cache

from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager
import logging

from .base_config import BaseConfig
from .base_exception import InternalBaseException
from .const import LOG_DEFAULT_LOGGER_NAME, LOG_FMT, JWT_TOKEN_INVALID_MESSAGE, JWT_TOKEN_EXPIRED_MESSAGE
from .database import db
from .utils import update_dict_with_cast
from .version import version

class BaseFactory(metaclass=ABCMeta):
    @abstractmethod
    @lru_cache()
    def get_app_config(self) -> BaseConfig:
        """
        Each factory should define what config it wants.
        """

    def __load_local_config(self, app):
        dotenv.load_dotenv(override=True)
        update_dict_with_cast(app.config, os.environ)

    def __setup_main_logger(self, app, logger_name=LOG_DEFAULT_LOGGER_NAME, level=logging.DEBUG):
        logger = self.__setup_logger(app, logger_name, level)
        app.logger = logger

    def __setup_logger(self, app, logger_name, level=logging.INFO):
        logger = logging.getLogger(logger_name)
        logger.setLevel(level)

        stream_handler = logging.StreamHandler()
        stream_handler.setFormatter(logging.Formatter(LOG_FMT))
        logger.addHandler(stream_handler)
        return logger

    def create_app(self):
        app = Flask(__name__)
        app.config.from_object(self.get_app_config())
        self.__load_local_config(app)
        self.__setup_main_logger(app)

        app.jwt = JWTManager(app)
        app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(seconds=app.config["JWT_ACCESS_TOKEN_EXPIRES_SECONDS"])
        app.config["JWT_REFRESH_TOKEN_EXPIRES"] = timedelta(seconds=app.config["JWT_REFRESH_TOKEN_EXPIRES_SECONDS"])
        CORS(app)

        db.init_app(app)
        app.db = db

        @app.before_request
        def before_request():
            request.start_time = datetime.now(UTC)
            data = request.get_json(silent=True) if request.content_type == 'application/json' else None
            form = request.form.to_dict()
            app.logger.info(f"Request: method: {request.method}, path: {request.path}, data: {data}, form: {form}, start_time: {request.start_time}")

        @app.after_request
        def after_request(response):
            response_data = response.get_json() if response.is_json else None
            end_time = datetime.now(UTC)
            app.logger.info(f"Response: status_code: {response.status_code}, data: {response_data}, start_time: {request.start_time}, end_time: {end_time}, seconds: {end_time - request.start_time}")
            return response

        @app.jwt.invalid_token_loader
        def invalid_token_callback(jwt_header):
            # 這裡 log 和 response 的 message 有些差異。對使用者而言 invalid token 和 expired token 是一樣的，都需要透過重新登入來解決。
            status_code = 401
            app.logger.warning(JWT_TOKEN_INVALID_MESSAGE)
            response = jsonify({
                "code": status_code,
                "message": JWT_TOKEN_EXPIRED_MESSAGE
            })
            response.status_code = status_code
            return response

        @app.jwt.expired_token_loader
        def expired_token_callback(jwt_header, jwt_payload):
            status_code = 401
            app.logger.warning(JWT_TOKEN_EXPIRED_MESSAGE)
            response =  jsonify({
                "code": status_code,
                "message": JWT_TOKEN_EXPIRED_MESSAGE
            })
            response.status_code = status_code
            return response

        @app.errorhandler(InternalBaseException)
        def http_exception_handler(error):
            if error.log_message:
                app.logger.warning(error.log_message)

            response = jsonify({
                "message": error.message,
                "code": error.status_code
            })
            response.status_code = error.status_code
            return response

        @app.route('/hello', methods=['GET'])
        def hello():
            return {
                'data': {
                    'version': version
                }
            }

        return app