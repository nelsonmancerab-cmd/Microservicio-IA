# Microservicio IA - Clasificación Inteligente de Solicitudes

## Descripción

Microservicio REST desarrollado en FastAPI que utiliza modelos LLM mediante Groq para analizar y clasificar solicitudes empresariales automáticamente.

La solución permite:

- Clasificar solicitudes automáticamente
- Priorizar casos según reglas de negocio
- Incorporar nuevas empresas fácilmente
- Agregar nuevas categorías
- Integrarse con plataformas externas
- Ejecutarse localmente sin necesidad de despliegue cloud

---

# Tecnologías Utilizadas

- Python
- FastAPI
- Groq API
- Llama 3.3 70B
- Swagger/OpenAPI
- Uvicorn

---

# Arquitectura

El proyecto se encuentra desacoplado por capas para facilitar escalabilidad y mantenibilidad.

## Estructura

```bash
app/
│
├── api/
│   └── routes.py
│
├── services/
│   ├── ai_service.py
│   └── external_case_service.py
│
├── config/
│   └── company_rules.py
│
└── main.py
```

## Responsabilidades

| Componente | Responsabilidad |
|---|---|
| api | Exposición de endpoints REST |
| services | Lógica de negocio y conexión IA |
| config | Reglas empresariales desacopladas |
| external services | Integraciones externas |

---

# Variables de Entorno

Crear archivo `.env`

```env
GROQ_API_KEY=TU_API_KEY
```

---

# Instalación Local

## 1. Clonar repositorio

```bash
git clone https://github.com/nelsonmancerab-cmd/Microservicio-IA-Seguros-Bolivar-LLM.git
```

---

## 2. Crear entorno virtual

```bash
python -m venv venv
```

---

## 3. Activar entorno virtual

### Windows

```bash
venv\Scripts\activate
```

---

## 4. Instalar dependencias

```bash
pip install -r requirements.txt
```

---

## 5. Ejecutar microservicio

```bash
uvicorn app.main:app --reload
```

---

# Swagger

Documentación automática disponible en:

```bash
http://127.0.0.1:8000/docs
```

---

# Endpoint Principal

## POST /procesar

### Request

```json
{
  "compania": "GASES DEL ORINOCO",
  "solicitud_descripcion": "Mi estufa tiene una fuga de gas urgente"
}
```

---

### Response

```json
{
  "tipo": "Emergencia",
  "prioridad": "Alta",
  "proximo_paso": "GESTION_EXTERNA",
  "justificacion": "Existe riesgo de seguridad por fuga de gas"
}
```

---

# Escalabilidad

La arquitectura permite:

- Incorporar nuevas empresas sin modificar el núcleo
- Agregar nuevas categorías
- Integrar nuevas plataformas externas
- Modificar reglas de prioridad por empresa
- Reemplazar proveedor LLM fácilmente

---

# Estrategia de IA

Se utilizó un enfoque híbrido basado en:

- LLM para comprensión semántica
- Reglas de negocio para prioridades empresariales

Esto permite flexibilidad, precisión y escalabilidad.

---

# Propuesta Cloud

Para despliegue cloud se propone:

- Docker
- AWS ECS / Azure Container Apps
- API Gateway
- Secrets Manager
- CloudWatch para monitoreo

---

# Autor

Nelson Mancera