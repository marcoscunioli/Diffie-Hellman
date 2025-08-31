import streamlit as st
import random

# Funciones auxiliares
def es_primo(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def es_raiz_primitiva(a, q):
    factores = set()
    phi = q - 1
    n = phi
    i = 2
    while i * i <= n:
        if n % i == 0:
            factores.add(i)
            while n % i == 0:
                n //= i
        i += 1
    if n > 1:
        factores.add(n)
    for f in factores:
        if pow(a, phi // f, q) == 1:
            return False
    return True

# Interfaz principal
st.title("🔐 Interactivo de Diffie-Hellman")
st.markdown("Especialista en Ciberseguridad - Marcos Cunioli")

opcion = st.radio("Seleccione una opción:", ["1. Generar clave pública", "2. Calcular clave compartida", "3. Modo desafío automático"])

if opcion == "1. Generar clave pública":
    st.subheader("Paso 1: Ingrese parámetros públicos y su clave privada")
    q = st.number_input("Número primo (q)", min_value=3, step=1, format="%d")
    a = st.number_input("Raíz primitiva (a < q)", min_value=2, step=1, format="%d")
    clave_privada = st.number_input("Clave privada (menor que q)", min_value=2, step=1, format="%d")

    if st.button("Calcular clave pública"):
        if not es_primo(q):
            st.error("❌ El número q no es primo.")
        elif a >= q:
            st.error("❌ 'a' debe ser menor que q.")
        elif clave_privada >= q:
            st.error("❌ La clave privada debe ser menor que q.")
        else:
            clave_publica = pow(a, clave_privada, int(q))
            st.success(f"✅ Tu clave pública es: {clave_publica}")
            st.markdown(f"🧮 Se aplicó: `pow({a}, {clave_privada}, {q})`")
            if not es_raiz_primitiva(a, q):
                st.warning("⚠️ 'a' podría no ser una raíz primitiva válida para q.")
            st.info(f"👀 Un atacante (Eve) vería: q = {q}, a = {a}, Ya = {clave_publica}\n🔒 Pero no conoce tu clave privada: {clave_privada}, ni podrá calcular la clave compartida sin ella.")
            st.download_button("📥 Descargar clave pública", str(clave_publica), file_name="mi_clave_publica.txt")

elif opcion == "2. Calcular clave compartida":
    st.subheader("Paso 2: Ingrese su clave privada y la clave pública ajena")
    q = st.number_input("Número primo utilizado (q)", min_value=3, step=1, format="%d")
    clave_privada = st.number_input("Tu clave privada", min_value=2, step=1, format="%d")
    clave_publica_ajena = st.number_input("Clave pública de la otra persona", min_value=2, step=1, format="%d")

    st.info(f"👀 Un atacante (Eve) vería: q = {q}, Yb = {clave_publica_ajena}\n🔒 Pero no conoce tu clave privada: {clave_privada}, ni podrá calcular la clave compartida sin ella.")

    if st.button("Calcular clave compartida"):
        if not es_primo(q):
            st.error("❌ El número q no es primo.")
        else:
            clave_compartida = pow(clave_publica_ajena, clave_privada, int(q))
            st.success(f"🔑 Clave compartida calculada: {clave_compartida}")
            st.markdown(f"🧮 Se aplicó: `pow({clave_publica_ajena}, {clave_privada}, {q})`")
            st.download_button("📥 Descargar clave compartida", str(clave_compartida), file_name="mi_clave_compartida.txt")

elif opcion == "3. Modo desafío automático":
    st.subheader("🧠 Modo desafío aleatorio")
    q = random.choice([97, 113, 193, 211, 233])
    a = random.randint(2, q - 1)
    while not es_raiz_primitiva(a, q):
        a = random.randint(2, q - 1)
    clave_privada = random.randint(2, q - 2)
    clave_publica = pow(a, clave_privada, q)

    st.markdown(f"- Número primo (q): `{q}`")
    st.markdown(f"- Raíz primitiva (a): `{a}`")
    st.markdown(f"- Clave privada generada: `{clave_privada}`")
    st.markdown(f"- Clave pública generada: `{clave_publica}`")
    st.markdown(f"🧮 Se aplicó: `pow({a}, {clave_privada}, {q})`")

    st.info(f"""👀 Un atacante (Eve) vería:
- q = {q}
- a = {a}
- Ya = {clave_publica}

🔒 Pero no conoce tu clave privada: {clave_privada}, ni podrá calcular la clave compartida sin ella.""")

st.divider()
st.markdown("🔎 **¿Sabías que...?**")
st.markdown("- Este protocolo se usa en HTTPS, Signal, VPNs y otras tecnologías seguras.")
st.markdown("- Variantes modernas como ECDH usan curvas elípticas para mayor eficiencia y seguridad.")
