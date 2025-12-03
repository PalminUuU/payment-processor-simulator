from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from crypto.strategies.encriptions.rsa_strategy import RsaEncryptStrategy, RsaDecryptStrategy
from crypto.strategies.encriptions.rsa_oaep_strategy import RsaOaepEncryptStrategy, RsaOaepDecryptStrategy
from crypto.strategies.encriptions.aes_strategy import AesEncryptStrategy, AesDecryptStrategy
from crypto.strategies.encriptions.aes_gcm_strategy import AesGcmEncryptStrategy, AesGcmDecryptStrategy
from crypto.strategies.encriptions.pgp_strategy import PgpEncryptStrategy, PgpDecryptStrategy
from security.utils.logger_observer import LoggerObserver

from security.apps.lib.deep_map import deep_map
from security.apps.lib.responses import (
    EncryptionError,
    DecryptionError
)

class UtilidadesEncriptadoView:

    @api_view(['POST'])
    def encrypt_rsa(request):
        logger = LoggerObserver(request)
        logger.add_logger("encrypt_rsa", "init", "info")

        try:
            data = request.data.get('data')
            public_key = request.data.get('publicKey')

            rsa_stg = RsaEncryptStrategy(public_key)
            encrypted_data = deep_map(
                lambda message: rsa_stg.execute(message),
                data
            )

            logger.add_logger("encrypt_rsa", "valido", "info", (encrypted_data))
            return Response(encrypted_data, status=status.HTTP_200_OK)
        except Exception as e:
            logger.add_logger("encrypt_rsa", "no valido", "error", (str(e)))
            return EncryptionError('Ocurrio un error al encriptar los datos')

    @api_view(['POST'])
    def decrypt_rsa(request):
        logger = LoggerObserver(request)
        logger.add_logger("decrypt_rsa", "init", "info")

        try:
            data = request.data.get('data')
            private_key = request.data.get('privateKey')

            rsa_stg = RsaDecryptStrategy(private_key)
            decrypted_data = deep_map(
                lambda cipher_text: rsa_stg.execute(cipher_text),
                data
            )

            logger.add_logger("decrypt_rsa", "valido", "info", (decrypted_data))
            return Response(decrypted_data, status=status.HTTP_200_OK)
        except Exception as e:
            logger.add_logger("decrypt_rsa", "no valido", "error", (str(e)))
            return DecryptionError('Ocurrio un error al desencriptar los datos')

    @api_view(['POST'])
    def encrypt_rsa_oaep(request):
        logger = LoggerObserver(request)
        logger.add_logger("encrypt_rsa_oaep", "init", "info")
        try:
            data = request.data.get('data')
            public_key = request.data.get('publicKey')

            rsa_oaep_stg = RsaOaepEncryptStrategy(public_key)
            encrypted_data = deep_map(
                lambda message: rsa_oaep_stg.execute(message),
                data
            )

            logger.add_logger("encrypt_rsa_oaep", "valido", "info", (encrypted_data))
            return Response(encrypted_data, status=status.HTTP_200_OK)
        except Exception as e:
            logger.add_logger("encrypt_rsa_oaep", "no valido", "error", (str(e)))
            return EncryptionError('Ocurrio un error al encriptar los datos')

    @api_view(['POST'])
    def decrypt_rsa_oaep(request):
        logger = LoggerObserver(request)
        logger.add_logger("decrypt_rsa_oaep", "init", "info")
        try:
            data = request.data.get('data')
            private_key = request.data.get('privateKey')

            rsa_oaep_stg = RsaOaepDecryptStrategy(private_key)
            decrypted_data = deep_map(
                lambda cipher_text: rsa_oaep_stg.execute(cipher_text),
                data
            )

            logger.add_logger("decrypt_rsa_oaep", "valido", "info", (decrypted_data))
            return Response(decrypted_data, status=status.HTTP_200_OK)
        except Exception as e:
            logger.add_logger("decrypt_rsa_oaep", "no valido", "error", (str(e)))
            return DecryptionError('Ocurrio un error al desencriptar los datos')

    @api_view(['POST'])
    def encrypt_aes(request):
        logger = LoggerObserver(request)
        logger.add_logger("encrypt_aes", "init", "info")
        try:
            data = request.data.get('data')
            symmetric_key = request.data.get('symmetricKey')
            hmac_key = request.data.get('hmacKey')

            aes_stg = AesEncryptStrategy(symmetric_key, hmac_key)
            encrypted_data = deep_map(
                lambda message: aes_stg.execute(message),
                data
            )

            logger.add_logger("encrypt_aes", "valido", "info", (encrypted_data))
            return Response(encrypted_data, status=status.HTTP_200_OK)
        except Exception as e:
            logger.add_logger("encrypt_aes", "no valido", "error", (str(e)))
            return EncryptionError('Ocurrio un error al encriptar los datos')

    @api_view(['POST'])
    def decrypt_aes(request):
        logger = LoggerObserver(request)
        logger.add_logger("decrypt_aes", "init", "info")
        try:
            data = request.data.get('data')
            symmetric_key = request.data.get('symmetricKey')
            hmac_key = request.data.get('hmacKey')

            aes_stg = AesDecryptStrategy(symmetric_key, hmac_key)
            decrypted_data = deep_map(
                lambda cipher_text: aes_stg.execute(cipher_text),
                data
            )

            logger.add_logger("decrypt_aes", "valido", "info", (decrypted_data))
            return Response(decrypted_data, status=status.HTTP_200_OK)
        except Exception as e:
            logger.add_logger("decrypt_aes", "no valido", "error", (str(e)))
            return DecryptionError('Ocurrio un error al desencriptar los datos')

    @api_view(['POST'])
    def encrypt_aes_gsm(request):
        logger = LoggerObserver(request)
        logger.add_logger("encrypt_aes_gsm", "init", "info")
        try:
            data = request.data.get('data')
            symmetric_key = request.data.get('symmetricKey')
            hmac_key = request.data.get('hmacKey')

            aes_gcm_stg = AesGcmEncryptStrategy(symmetric_key, hmac_key)
            encrypted_data = deep_map(
                lambda message: aes_gcm_stg.execute(message),
                data
            )

            logger.add_logger("encrypt_aes_gsm", "valido", "info", (encrypted_data))
            return Response(encrypted_data, status=status.HTTP_200_OK)
        except Exception as e:
            logger.add_logger("encrypt_aes_gsm", "no valido", "error")
            return EncryptionError('Ocurrio un error al encriptar los datos')

    @api_view(['POST'])
    def decrypt_aes_gsm(request):
        logger = LoggerObserver(request)
        logger.add_logger("decrypt_aes_gsm", "init", "info")
        try:
            data = request.data.get('data')
            symmetric_key = request.data.get('symmetricKey')
            hmac_key = request.data.get('hmacKey')

            aes_gcm_stg = AesGcmDecryptStrategy(symmetric_key, hmac_key)
            decrypted_data = deep_map(
                lambda cipher_text: aes_gcm_stg.execute(cipher_text),
                data
            )

            logger.add_logger("decrypt_aes_gsm", "valido", "info", (decrypted_data))
            return Response(decrypted_data, status=status.HTTP_200_OK)
        except Exception as e:
            logger.add_logger("decrypt_aes_gsm", "no valido", "error")
            return DecryptionError('Ocurrio un error al desencriptar los datos')

    @api_view(['POST'])
    def encryp_pgp(request):
        logger = LoggerObserver(request)
        logger.add_logger("encrypt_pgp", "init", "info")
        try:
            data = request.data.get('data')
            public_key = request.data.get('publicKey')
            pgp_stg = PgpEncryptStrategy(public_key)
            encrypted_data = deep_map(
                lambda message: pgp_stg.execute(message),
                data
            )
            logger.add_logger("encrypt_pgp", "valido", "info", (encrypted_data))
            return Response(encrypted_data, status=status.HTTP_200_OK)
        except Exception as e:
            logger.add_logger("encrypt_pgp", "no valido", "error")
            return EncryptionError('Ocurrio un error al encriptar los datos')

    @api_view(['POST'])
    def decrypt_pgp(request):
        logger = LoggerObserver(request)
        logger.add_logger("decrypt_pgp", "init", "info")
        try:
            data = request.data.get('data')
            private_key = request.data.get('privateKey')
            passphrase = request.data.get('claveSeguridad')
            pgp_stg = PgpDecryptStrategy(private_key,passphrase)
            decrypted_data = deep_map(
                lambda cipher_text: pgp_stg.execute(cipher_text),
                data
            )
            logger.add_logger("decrypt_pgp", "valido", "info", (decrypted_data))
            return Response(decrypted_data, status=status.HTTP_200_OK)
        except Exception as e:
            logger.add_logger("decrypt_pgp", "no valido", "error")
            return DecryptionError('Ocurrio un error al desencriptar los datos')    