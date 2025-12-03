// src/pages/PaymentPage.jsx
import React, { useState } from 'react';
import { useLocation } from 'react-router-dom';
import './PaymentPage.css';
import { toast } from 'react-toastify';

function PaymentPage() {
    const { state } = useLocation();
    const email = state?.email || 'No definido';

    const [form, setForm] = useState({
        idEmisor: '',
        numeroTarjeta: '',
        mesCaducidad: '',
        añoCaducidad: '',
        cvv: '',
        nombreCompleto: '',
        direccionFacturacion: '',
        monto: ''
    });

    const [message, setMessage] = useState(null);

    const handleChange = (e) => {
        setForm({ ...form, [e.target.name]: e.target.value });
    };

    const handleSubmit = async (e) => {
        e.preventDefault();

        try {
            // 1. Solicitar llaves
            const resLlaves = await fetch(`${process.env.REACT_APP_SECURITY_HOST}/cards/security/v1/llaves`);
            if (!resLlaves.ok) throw new Error('Error obteniendo llaves');
            const llaves = await resLlaves.json();

            const { idAcceso, accesoPublico } = llaves;
            const publicKey = accesoPublico;

            // 2. Datos a encriptar
            const datosAEncriptar = {
                numeroTarjeta: form.numeroTarjeta,
                mesCaducidad: form.mesCaducidad,
                añoCaducidad: form.añoCaducidad,
                cvv: form.cvv,
                nombreCompleto: form.nombreCompleto,
                direccionFacturacion: form.direccionFacturacion,
                monto: form.monto
            };

            // 3. Encriptar datos
            const resEncrypt = await fetch(`${process.env.REACT_APP_SECURITY_HOST}/cards/security/v1/util/encryptRSAOAEP`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    data: [datosAEncriptar],
                    publicKey: publicKey
                })
            });

            if (!resEncrypt.ok) throw new Error('Error en la encriptación');
            const encryptedArray = await resEncrypt.json();
            const encrypted = encryptedArray[0];

            // 4. Combinar con idEmisor
            const finalPayload = {
                idEmisor: parseInt(form.idEmisor),
                ...encrypted
            };

            // 5. Enviar a la API de pagos
            const resPago = await fetch(`${process.env.REACT_APP_BACKEND_HOST}/cards/transactions/v1/payments`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'x-id-acceso': idAcceso
                },
                body: JSON.stringify(finalPayload)
            });

            if (resPago.status === 200 || resPago.status === 201) {
                const result = await resPago.json();
                toast.success('✅ Pago procesado correctamente');

                // 🧼 Limpiar el formulario
                setForm({
                    idEmisor: '',
                    numeroTarjeta: '',
                    mesCaducidad: '',
                    añoCaducidad: '',
                    cvv: '',
                    nombreCompleto: '',
                    direccionFacturacion: '',
                    monto: ''
                });

                console.log('Respuesta del pago:', result);
            } else {
                const err = await resPago.json();
                toast.error(`❌ Error en el pago: ${err?.error || 'desconocido'}`);
            }

        } catch (err) {
            console.error(err);
            toast.error(`⚠️ Error inesperado: ${err.message}`);
        }
    };

    return (
        <div className="payment-container">
            <form className="payment-form" onSubmit={handleSubmit}>
                <h2>Pago con Tarjeta</h2>
                <p className="user-email">Sesión iniciada con: <strong>{email}</strong></p>

                <select name="idEmisor" value={form.idEmisor} onChange={handleChange} required>
                    <option value="">Selecciona Emisor</option>
                    <option value="1">VISA</option>
                    <option value="2">MASTERCARD</option>
                    <option value="3">AMEX</option>
                    <option value="4">CARNET</option>
                </select>

                <input type="text" name="numeroTarjeta" placeholder="Número de Tarjeta (16 dígitos)" maxLength="16" value={form.numeroTarjeta} onChange={handleChange} required />
                <div className="expiry-row">
                    <input type="text" name="mesCaducidad" placeholder="MM" maxLength="2" value={form.mesCaducidad} onChange={handleChange} required />
                    <input type="text" name="añoCaducidad" placeholder="AAAA" maxLength="4" value={form.añoCaducidad} onChange={handleChange} required />
                </div>

                <input type="text" name="cvv" placeholder="CVV (3 dígitos)" maxLength="3" value={form.cvv} onChange={handleChange} required />
                <input type="text" name="nombreCompleto" placeholder="Nombre Completo" value={form.nombreCompleto} onChange={handleChange} required />
                <input type="text" name="direccionFacturacion" placeholder="Dirección de Facturación" value={form.direccionFacturacion} onChange={handleChange} required />
                <input type="text" name="monto" placeholder="Monto $" value={form.monto} onChange={handleChange} required />

                <button type="submit">Enviar Pago</button>

                {message && <p className="msg">{message}</p>}
            </form>
        </div>
    );
}

export default PaymentPage;