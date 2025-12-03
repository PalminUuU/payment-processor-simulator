from datetime import datetime
from pydantic import BaseModel, Field

class GeneratedKeysModel(BaseModel):
    keys_id: str = Field(serialization_alias='idAcceso')
    public_key: str = Field(serialization_alias='accesoPublico')
    private_key: str = Field(serialization_alias='accesoPrivado')
    symmetric_key: str = Field(serialization_alias='accesoSimetrico')
    hmac_auth: str = Field(serialization_alias='codigoAutentificacionHash')
    expiration: str
