from crypto.tools import Algorithms


##########################################################################
# DECRYPT #
##########################################################################
payment_decrypt_spec = {
"numeroTarjeta": Algorithms.RSA_OAEP,
"mesCaducidad": Algorithms.RSA_OAEP,
"añoCaducidad": Algorithms.RSA_OAEP,
"cvv":Algorithms.RSA_OAEP,
"nombreCompleto": Algorithms.RSA_OAEP,
"direccionFacturacion": Algorithms.RSA_OAEP,
"monto": Algorithms.RSA_OAEP,
}

reload_decrypt_spec ={
    "numeroTarjeta": Algorithms.RSA_OAEP,
    "monto": Algorithms.RSA_OAEP,
}
##########################################################################
# Encrypt#
##########################################################################
payment_encrypt_spec = {
    "idTransaccion": Algorithms.RSA_OAEP,
    "fechaHoraTransaccion": Algorithms.RSA_OAEP,
    "monto": Algorithms.RSA_OAEP,
    "destinatario": Algorithms.RSA_OAEP,
}

reload_encrypt_spec = {
    "idTransaccion": Algorithms.RSA_OAEP
}