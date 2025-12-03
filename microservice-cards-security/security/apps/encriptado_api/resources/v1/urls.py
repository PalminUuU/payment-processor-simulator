from django.urls import path
from security.apps.encriptado_api.resources.v1.views import UtilidadesEncriptadoView

path_prefix = "/util"

urlpatterns = [
    path(f"{path_prefix}/encryptRSA", UtilidadesEncriptadoView.encrypt_rsa),
    path(f"{path_prefix}/decryptRSA", UtilidadesEncriptadoView.decrypt_rsa),
    path(f"{path_prefix}/encryptRSAOAEP", UtilidadesEncriptadoView.encrypt_rsa_oaep),
    path(f"{path_prefix}/decryptRSAOAEP", UtilidadesEncriptadoView.decrypt_rsa_oaep),
    path(f"{path_prefix}/encryptAES", UtilidadesEncriptadoView.encrypt_aes),
    path(f"{path_prefix}/decryptAES", UtilidadesEncriptadoView.decrypt_aes),
    path(f"{path_prefix}/encryptAESGSM", UtilidadesEncriptadoView.encrypt_aes_gsm),
    path(f"{path_prefix}/decryptAESGSM", UtilidadesEncriptadoView.decrypt_aes_gsm),
    path(f"{path_prefix}/encryptPGP", UtilidadesEncriptadoView.encryp_pgp),
    path(f"{path_prefix}/decryptPGP", UtilidadesEncriptadoView.decrypt_pgp),
]
