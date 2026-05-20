from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from datetime import datetime
from typing import Any

import streamlit as st


APP_TITLE = "Asistente Inteligente Comercial - KraftPack Perú"

SPRINT_INFO = {
    "nombre": "Sprint 3",
    "enfoque": "Razonamiento y Herramientas",
    "periodo": "06/05/2026 al 20/05/2026",
    "metodologia": "CRISP-ML + Scrum",
    "objetivo": (
        "implementar un agente capaz de interpretar consultas del cliente, "
        "recomendar productos y usar herramientas de apoyo para responder de forma contextualizada."
    ),
}


CATALOG = [
    {
        "codigo": "KP-PK-001",
        "producto": "Papel kraft en rollo",
        "categoria": "papel kraft",
        "uso": "envoltura, protección de productos, despacho y presentación natural",
        "sostenible": "Material reciclable y de apariencia ecológica",
        "precio_base": 120.0,
        "unidad": "rollo",
        "stock": 42,
    },
    {
        "codigo": "KP-BD-002",
        "producto": "Bolsa kraft para delivery",
        "categoria": "bolsas",
        "uso": "delivery, take away, restaurantes, cafeterías y comercios",
        "sostenible": "Alternativa reciclable frente a bolsas plásticas",
        "precio_base": 0.85,
        "unidad": "unidad",
        "stock": 2500,
    },
    {
        "codigo": "KP-CA-003",
        "producto": "Caja kraft para alimentos",
        "categoria": "cajas",
        "uso": "alimentos secos, comida rápida, pastelería y empaques de despacho",
        "sostenible": "Cartón kraft reciclable para packaging alimentario",
        "precio_base": 1.45,
        "unidad": "unidad",
        "stock": 1600,
    },
    {
        "codigo": "KP-EE-004",
        "producto": "Envase ecológico biodegradable",
        "categoria": "envases",
        "uso": "alimentos, muestras, productos naturales y empaques sostenibles",
        "sostenible": "Diseñado para reducir impacto ambiental",
        "precio_base": 1.2,
        "unidad": "unidad",
        "stock": 900,
    },
    {
        "codigo": "KP-PE-005",
        "producto": "Packaging personalizado kraft",
        "categoria": "packaging sostenible",
        "uso": "marcas, emprendimientos, regalos corporativos y presentación comercial",
        "sostenible": "Diseño adaptable con materiales de enfoque ecológico",
        "precio_base": 2.1,
        "unidad": "unidad",
        "stock": 500,
    },
]


USER_STORIES = [
    {
        "Código": "HU-3.1",
        "Usuario": "Cliente comercial",
        "Necesidad": "Consultar productos de packaging sostenible de KraftPack Perú desde un asistente inteligente.",
        "Prioridad": "Alta",
        "Criterios de aceptación": "El agente interpreta solicitudes sobre papel kraft, bolsas, cajas, envases o empaques ecológicos y responde con una recomendación comercial breve.",
    },
    {
        "Código": "HU-3.2",
        "Usuario": "Cliente recurrente",
        "Necesidad": "Mantener el contexto de la consulta para continuar la conversación sin repetir el producto o necesidad.",
        "Prioridad": "Alta",
        "Criterios de aceptación": "El agente conserva producto, necesidad, herramienta usada y último resultado dentro de la memoria corta de sesión.",
    },
    {
        "Código": "HU-3.3",
        "Usuario": "Área comercial",
        "Necesidad": "Usar herramientas de apoyo para catálogo, recomendación, disponibilidad y cotización básica.",
        "Prioridad": "Alta",
        "Criterios de aceptación": "El agente invoca una herramienta simulada y muestra una respuesta contextualizada para KraftPack Perú.",
    },
    {
        "Código": "HU-3.4",
        "Usuario": "Equipo técnico",
        "Necesidad": "Registrar pruebas de razonamiento, herramientas, memoria y manejo de errores.",
        "Prioridad": "Media",
        "Criterios de aceptación": "La aplicación presenta casos de prueba funcionales con resultado esperado y resultado obtenido.",
    },
]


BACKLOG = [
    ["T-3.1", "Comprensión comercial", "Definir consultas frecuentes de clientes sobre empaques, papel kraft, bolsas, cajas y envases.", "Equipo Scrum", "2 días", "Objetivo y alcance comercial documentados"],
    ["T-3.2", "Diseño técnico", "Diseñar flujo de razonamiento y herramientas simuladas para catálogo, recomendación y cotización.", "Dev IA", "3 días", "Flujo de agente y matriz de herramientas"],
    ["T-3.3", "Implementación de tools", "Crear herramientas simuladas de consulta de catálogo, recomendador, cotización y disponibilidad.", "Dev IA", "5 días", "Herramientas ejecutándose desde el agente"],
    ["T-3.4", "Memoria corta", "Guardar producto consultado, necesidad del cliente, resultado y últimos mensajes.", "Dev IA", "5 días", "Memoria funcional por sesión"],
    ["T-3.5", "Validación funcional", "Probar consultas comerciales y manejo de errores.", "QA / Equipo", "2 días", "Registro de pruebas comerciales"],
    ["T-3.6", "Sprint Review", "Presentar asistente comercial inteligente para KraftPack Perú.", "Scrum Master", "1 día", "Demo local en Streamlit"],
]


TEST_CASES = [
    ["CP-3.1", "Consulta de catálogo", "¿Qué productos ofrecen?", "Lista categorías y productos principales de KraftPack Perú.", "Cumple: usa herramienta de catálogo simulado."],
    ["CP-3.2", "Recomendación", "Necesito bolsas para delivery", "Recomienda bolsa kraft para delivery y explica su uso comercial.", "Cumple: detecta necesidad y recomienda producto."],
    ["CP-3.3", "Cotización básica", "Necesito una cotización de 100 cajas para alimentos", "Calcula estimación referencial e indica que debe validarse con ventas.", "Cumple: usa herramienta de cotización simulada."],
    ["CP-3.4", "Memoria corta", "Dame más detalle sobre eso", "Usa el producto o necesidad consultada previamente.", "Cumple: responde desde memoria de sesión."],
    ["CP-3.5", "Manejo de error", "Necesito un producto industrial no relacionado", "Informa que no identifica una solución en catálogo y solicita más datos.", "Cumple: error controlado sin perder la sesión."],
]


@dataclass
class ToolResult:
    ok: bool
    tool: str
    summary: str
    product: dict[str, Any] | None = None
    raw: dict[str, Any] | None = None


def init_state() -> None:
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "memory" not in st.session_state:
        st.session_state.memory = empty_memory()


def empty_memory() -> dict[str, Any]:
    return {
        "ultimos_mensajes": deque(maxlen=6),
        "producto_actual": None,
        "necesidad_actual": None,
        "negocio_actual": None,
        "herramienta_usada": None,
        "resultado_resumido": None,
        "timestamp": None,
    }


def normalize(text: str) -> str:
    replacements = str.maketrans(
        {
            "á": "a",
            "é": "e",
            "í": "i",
            "ó": "o",
            "ú": "u",
            "ñ": "n",
            "Á": "a",
            "É": "e",
            "Í": "i",
            "Ó": "o",
            "Ú": "u",
            "Ñ": "n",
        }
    )
    return text.translate(replacements).lower()


def detect_intent(text: str) -> str:
    normalized = normalize(text)
    if any(word in normalized for word in ["cotizacion", "cotizar", "precio", "cuanto cuesta", "presupuesto"]):
        return "cotizacion"
    if any(word in normalized for word in ["stock", "disponible", "disponibilidad", "tienen"]):
        return "disponibilidad"
    if any(word in normalized for word in ["recomiendas", "recomienda", "mi negocio", "ideal", "me conviene"]):
        return "recomendacion"
    if any(word in normalized for word in ["productos", "catalogo", "ofrecen", "venden"]):
        return "catalogo"
    if any(word in normalized for word in ["papel", "bolsa", "bolsas", "caja", "cajas", "envase", "empaque", "empaques", "delivery", "ecologico", "kraft", "packaging"]):
        return "recomendacion"
    if any(word in normalized for word in ["recuerdas", "consulta anterior", "contexto"]):
        return "memoria"
    if any(word in normalized for word in ["eso", "mas detalle", "más detalle", "detalle"]):
        return "continuidad"
    return "desconocido"


def detect_need(text: str) -> str | None:
    normalized = normalize(text)
    if "delivery" in normalized:
        return "delivery"
    if "alimento" in normalized or "comida" in normalized or "restaurant" in normalized or "pasteler" in normalized:
        return "alimentos"
    if "ecologic" in normalized or "sostenible" in normalized or "biodegradable" in normalized:
        return "packaging sostenible"
    if "papel" in normalized or "kraft" in normalized:
        return "papel kraft"
    if "bolsa" in normalized:
        return "bolsas"
    if "caja" in normalized:
        return "cajas"
    if "envase" in normalized:
        return "envases"
    return None


def detect_business(text: str) -> str | None:
    normalized = normalize(text)
    options = {
        "restaurante": ["restaurante", "cevicheria", "polleria", "cafeteria", "delivery"],
        "pastelería": ["pasteleria", "panaderia", "reposteria"],
        "tienda retail": ["tienda", "retail", "bodega", "boutique"],
        "emprendimiento sostenible": ["emprendimiento", "marca", "ecologico", "sostenible"],
    }
    for business, keywords in options.items():
        if any(keyword in normalized for keyword in keywords):
            return business
    return None


def detect_quantity(text: str) -> int | None:
    normalized = normalize(text)
    tokens = normalized.replace(",", " ").replace(".", " ").split()
    for token in tokens:
        if token.isdigit():
            return max(1, int(token))
    return None


def match_product(text: str, memory: dict[str, Any] | None = None) -> dict[str, Any] | None:
    normalized = normalize(text)
    need = detect_need(text)

    if "delivery" in normalized:
        return get_product_by_category("bolsas")
    if "alimento" in normalized or "comida" in normalized or "pasteler" in normalized:
        return get_product_by_category("cajas")
    if "ecologic" in normalized or "sostenible" in normalized or "biodegradable" in normalized:
        return get_product_by_category("packaging sostenible")
    if need:
        return get_product_by_category(need)

    if memory and memory.get("producto_actual"):
        return get_product_by_name(memory["producto_actual"])
    return None


def get_product_by_category(category: str) -> dict[str, Any] | None:
    normalized_category = normalize(category)
    for product in CATALOG:
        if normalize(product["categoria"]) == normalized_category:
            return product
    if normalized_category == "delivery":
        return get_product_by_category("bolsas")
    if normalized_category == "alimentos":
        return get_product_by_category("cajas")
    return None


def get_product_by_name(name: str) -> dict[str, Any] | None:
    normalized_name = normalize(name)
    for product in CATALOG:
        if normalize(product["producto"]) == normalized_name:
            return product
    return None


def catalog_tool() -> ToolResult:
    items = ", ".join(product["producto"] for product in CATALOG)
    summary = f"Catálogo simulado KraftPack Perú: {items}."
    return ToolResult(True, "Consulta de catálogo", summary, raw={"items": CATALOG})


def recommendation_tool(text: str, memory: dict[str, Any]) -> ToolResult:
    product = match_product(text, memory)
    business = detect_business(text) or memory.get("negocio_actual")

    if product is None:
        return ToolResult(
            False,
            "Recomendador de productos",
            "No se identificó una categoría clara del catálogo. Indique si necesita papel kraft, bolsas, cajas, envases o packaging sostenible.",
            raw={"input": text},
        )

    business_text = f" para {business}" if business else ""
    summary = (
        f"Recomendación comercial{business_text}: {product['producto']}. "
        f"Uso sugerido: {product['uso']}. Enfoque sostenible: {product['sostenible']}."
    )
    return ToolResult(True, "Recomendador de productos", summary, product=product, raw={"business": business})


def quote_tool(text: str, memory: dict[str, Any]) -> ToolResult:
    product = match_product(text, memory)
    quantity = detect_quantity(text)
    if product is None and quantity is None:
        return ToolResult(
            False,
            "Estimador básico de cotización",
            "Para elaborar una cotización referencial se requiere indicar tipo de producto, cantidad y medida o presentación deseada.",
            raw={"input": text, "quantity": quantity},
        )
    if product is None:
        return ToolResult(
            False,
            "Estimador básico de cotización",
            "Para estimar la cotización se requiere precisar el producto: papel kraft, bolsas, cajas, envases o packaging sostenible.",
            raw={"input": text, "quantity": quantity},
        )
    if quantity is None:
        return ToolResult(
            False,
            "Estimador básico de cotización",
            f"Para cotizar {product['producto']} se requiere indicar cantidad, medida o presentación solicitada.",
            raw={"input": text, "quantity": quantity},
        )

    subtotal = quantity * float(product["precio_base"])
    summary = (
        f"Cotización referencial para {quantity} {product['unidad']}(es) de {product['producto']}: "
        f"S/ {subtotal:,.2f}. El monto es estimado y debe validarse con el área comercial de KraftPack Perú."
    )
    return ToolResult(
        True,
        "Estimador básico de cotización",
        summary,
        product=product,
        raw={"quantity": quantity, "subtotal": subtotal},
    )


def availability_tool(text: str, memory: dict[str, Any]) -> ToolResult:
    product = match_product(text, memory)
    if product is None:
        return ToolResult(
            False,
            "Verificador de disponibilidad",
            "No se pudo verificar disponibilidad porque no se identificó el producto solicitado.",
            raw={"input": text},
        )

    status = "disponibilidad alta" if product["stock"] >= 1000 else "disponibilidad moderada"
    summary = f"Disponibilidad simulada: {product['producto']} presenta {status} con {product['stock']} {product['unidad']}(es) referenciales."
    return ToolResult(True, "Verificador de disponibilidad", summary, product=product, raw={"stock": product["stock"]})


def update_memory(user_text: str, response: str, result: ToolResult | None, need: str | None = None) -> None:
    memory = st.session_state.memory
    memory["ultimos_mensajes"].append({"rol": "cliente", "contenido": user_text})
    memory["ultimos_mensajes"].append({"rol": "agente", "contenido": response})
    if result and result.product:
        memory["producto_actual"] = result.product["producto"]
    if need:
        memory["necesidad_actual"] = need
    business = detect_business(user_text)
    if business:
        memory["negocio_actual"] = business
    memory["herramienta_usada"] = result.tool if result else None
    memory["resultado_resumido"] = result.summary if result else response
    memory["timestamp"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def format_commercial_response(result: ToolResult) -> str:
    if result.ok:
        return f"KraftPack Perú le informa: {result.summary}"
    return f"KraftPack Perú le informa: {result.summary}"


def memory_response() -> str:
    memory = st.session_state.memory
    product = memory.get("producto_actual") or "sin producto registrado"
    need = memory.get("necesidad_actual") or "sin necesidad registrada"
    tool = memory.get("herramienta_usada") or "sin herramienta ejecutada"
    result = memory.get("resultado_resumido") or "sin resultado previo"
    return (
        f"En esta sesión se conserva como contexto: producto: {product}; "
        f"necesidad: {need}; herramienta utilizada: {tool}; último resultado: {result}"
    )


def continuity_response() -> str:
    memory = st.session_state.memory
    product_name = memory.get("producto_actual")
    if not product_name:
        return "Aún no se cuenta con un producto previo en memoria. Indique si busca papel kraft, bolsas, cajas, envases o empaques ecológicos."

    product = get_product_by_name(product_name)
    if not product:
        return "El producto previo no pudo recuperarse del catálogo simulado. Por favor, indique nuevamente la categoría requerida."

    return (
        f"Con base en la consulta anterior, la referencia corresponde a {product['producto']}. "
        f"Es una opción adecuada para {product['uso']}. También se puede validar disponibilidad o elaborar una cotización referencial."
    )


def agent_response(user_text: str) -> str:
    intent = detect_intent(user_text)
    need = detect_need(user_text)
    memory = st.session_state.memory

    if intent == "memoria":
        response = memory_response()
        update_memory(user_text, response, None, need)
        return response

    if intent == "continuidad":
        response = continuity_response()
        update_memory(user_text, response, None, need)
        return response

    if intent == "catalogo":
        result = catalog_tool()
    elif intent == "cotizacion":
        result = quote_tool(user_text, memory)
    elif intent == "disponibilidad":
        result = availability_tool(user_text, memory)
    elif intent == "recomendacion":
        result = recommendation_tool(user_text, memory)
    else:
        result = ToolResult(
            False,
            "Manejo de error comercial",
            "No se identificó una solicitud comercial clara. Puede consultar por papel kraft, bolsas para delivery, cajas para alimentos, envases o cotización.",
            raw={"input": user_text},
        )

    response = format_commercial_response(result)
    update_memory(user_text, response, result, need)
    return response


def append_agent_turn(user_text: str) -> None:
    st.session_state.messages.append({"role": "user", "content": user_text})
    response = agent_response(user_text)
    st.session_state.messages.append({"role": "assistant", "content": response})


def load_evidence_sequence() -> None:
    st.session_state.messages = []
    st.session_state.memory = empty_memory()
    sequence = [
        "qué productos ofrecen",
        "necesito papel kraft",
        "quiero bolsas para delivery",
        "necesito una cotización",
        "necesito una cotización de 100 cajas para alimentos",
        "qué recuerdas de mi consulta anterior",
        "necesito un insumo químico industrial",
    ]
    for prompt in sequence:
        append_agent_turn(prompt)


def render_context_section() -> None:
    st.info(
        "**Sprint 3: Razonamiento y Herramientas**\n\n"
        "**Metodología:** CRISP-ML + Scrum\n\n"
        "**Objetivo:** implementar un agente capaz de interpretar consultas del cliente, "
        "recomendar productos y usar herramientas de apoyo para responder de forma contextualizada."
    )


def render_report() -> None:
    render_context_section()

    st.subheader("1. Objetivo general del sprint")
    st.write(
        "Desarrollar un asistente comercial inteligente para KraftPack Perú, orientado a interpretar consultas de clientes sobre "
        "empaques, papel kraft, bolsas, cajas, envases y soluciones de packaging sostenible, usando razonamiento básico, "
        "herramientas simuladas y memoria a corto plazo."
    )

    st.subheader("2. Alcance del sprint")
    st.write(
        "El alcance comprende un flujo de atención comercial en Streamlit, herramientas simuladas de catálogo, recomendación, "
        "cotización y disponibilidad, además de memoria de sesión para conservar el producto o necesidad consultada."
    )

    st.subheader("3. Historias de usuario")
    st.dataframe(USER_STORIES, use_container_width=True, hide_index=True)

    st.subheader("4. Backlog del sprint")
    st.dataframe(
        BACKLOG,
        use_container_width=True,
        hide_index=True,
        column_config={
            0: "ID",
            1: "Actividad",
            2: "Descripción",
            3: "Responsable",
            4: "Duración",
            5: "Evidencia esperada",
        },
    )

    st.subheader("5. Flujo de interacción usuario-agente")
    st.code(
        """Cliente -> Consulta comercial -> Análisis de intención
        -> Identificación de producto o necesidad
        -> Selección de herramienta simulada
        -> Catálogo / Recomendador / Cotización / Disponibilidad
        -> Respuesta comercial breve
        -> Actualización de memoria corta""",
        language="text",
    )

    st.subheader("6. Herramientas simuladas")
    st.write(
        "La aplicación incorpora cuatro herramientas de apoyo: consulta de catálogo, recomendador de productos, "
        "estimador básico de cotización y verificador de disponibilidad. Estas herramientas permiten evidenciar el uso "
        "de tools en el Sprint 3 sin depender de credenciales externas."
    )

    st.subheader("7. Memoria a corto plazo")
    st.write(
        "La memoria conserva los últimos mensajes, producto actual, necesidad detectada, negocio mencionado, herramienta usada, "
        "resultado resumido y fecha de la interacción."
    )

    st.subheader("8. Casos de prueba funcionales")
    st.dataframe(
        TEST_CASES,
        use_container_width=True,
        hide_index=True,
        column_config={0: "ID", 1: "Caso", 2: "Entrada", 3: "Resultado esperado", 4: "Resultado obtenido"},
    )

    st.subheader("9. Catálogo simulado para la demo")
    st.dataframe(CATALOG, use_container_width=True, hide_index=True)

    st.subheader("10. Conclusión breve")
    st.write(
        "El Sprint 3 demuestra un incremento funcional para KraftPack Perú mediante un asistente comercial con razonamiento básico, "
        "herramientas simuladas, memoria corta y manejo de errores. El prototipo permite atender consultas iniciales de clientes "
        "y sirve como base para una futura arquitectura multiagente o integración con sistemas reales de ventas."
    )


def render_demo() -> None:
    st.subheader("Demo funcional: asistente comercial KraftPack Perú")
    st.caption(
        "Pruebas sugeridas: 'necesito papel kraft', 'quiero bolsas para delivery', "
        "'necesito cajas para alimentos', 'qué productos ofrecen', 'necesito una cotización de 100 cajas'."
    )

    quick_prompts = [
        "Qué productos ofrecen",
        "Necesito papel kraft",
        "Quiero bolsas para delivery",
        "Necesito cajas para alimentos",
        "Quiero empaques ecológicos",
        "Necesito una cotización",
        "Necesito una cotización de 100 cajas para alimentos",
        "Qué producto me recomiendas para mi negocio de delivery",
    ]

    st.markdown("**Panel de evidencias del Sprint 3**")
    st.caption("Estos botones cargan consultas reales del asistente para facilitar capturas de pantalla reproducibles.")
    evidence_cols = st.columns(4)
    if evidence_cols[0].button("Evidencia completa"):
        load_evidence_sequence()
        st.rerun()
    if evidence_cols[1].button("Papel kraft"):
        append_agent_turn("necesito papel kraft")
        st.rerun()
    if evidence_cols[2].button("Bolsas delivery"):
        append_agent_turn("quiero bolsas para delivery")
        st.rerun()
    if evidence_cols[3].button("Cotización"):
        append_agent_turn("necesito una cotización")
        st.rerun()

    selected = st.selectbox("Consulta rápida", [""] + quick_prompts)
    if selected and st.button("Enviar consulta rápida"):
        append_agent_turn(selected)
        st.rerun()

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

    prompt = st.chat_input("Escriba una consulta comercial para KraftPack Perú")
    if prompt:
        append_agent_turn(prompt)
        st.rerun()

    st.divider()
    st.subheader("Estado de memoria a corto plazo")
    memory = st.session_state.memory.copy()
    memory["ultimos_mensajes"] = list(memory["ultimos_mensajes"])
    st.json(memory)

    if st.button("Reiniciar sesión de memoria"):
        st.session_state.messages = []
        st.session_state.memory = empty_memory()
        st.rerun()


def main() -> None:
    st.set_page_config(page_title=APP_TITLE, layout="wide")
    init_state()

    st.title(APP_TITLE)
    st.write("Asistente comercial para consultas sobre empaques, papel kraft, bolsas, cajas, envases y packaging sostenible.")

    cols = st.columns(4)
    cols[0].metric("Sprint", SPRINT_INFO["nombre"])
    cols[1].metric("Metodología", SPRINT_INFO["metodologia"])
    cols[2].metric("Enfoque", SPRINT_INFO["enfoque"])
    cols[3].metric("Periodo", SPRINT_INFO["periodo"])

    render_context_section()

    tab_report, tab_demo = st.tabs(["Informe Sprint 3", "Agente comercial"])
    with tab_report:
        render_report()
    with tab_demo:
        render_demo()


if __name__ == "__main__":
    main()
