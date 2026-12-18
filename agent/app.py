import hashlib
import hmac
import secrets
import sqlite3

DB_PATH = "usuarios.db"

# Parâmetros do scrypt (recomendação OWASP: N=2^17, r=8, p=1)
SCRYPT_N = 2**17
SCRYPT_R = 8
SCRYPT_P = 1
SCRYPT_MAXMEM = 2**28  # 256 MB, necessário para N=2^17


def gerar_hash_senha(senha: str) -> str:
    """Gera o hash da senha com salt aleatório. Use no cadastro/troca de senha."""
    salt = secrets.token_bytes(16)
    dk = hashlib.scrypt(senha.encode("utf-8"), salt=salt, n=SCRYPT_N,
                        r=SCRYPT_R, p=SCRYPT_P, maxmem=SCRYPT_MAXMEM)
    return f"scrypt${SCRYPT_N}${SCRYPT_R}${SCRYPT_P}${salt.hex()}${dk.hex()}"


def verificar_senha(senha: str, hash_armazenado: str) -> bool:
    try:
        algoritmo, n, r, p, salt_hex, hash_hex = hash_armazenado.split("$")
        if algoritmo != "scrypt":
            return False
        dk = hashlib.scrypt(senha.encode("utf-8"), salt=bytes.fromhex(salt_hex),
                            n=int(n), r=int(r), p=int(p), maxmem=SCRYPT_MAXMEM)
    except (ValueError, TypeError):
        return False
    # Comparação em tempo constante (evita timing attacks)
    return hmac.compare_digest(dk.hex(), hash_hex)


# Hash "fantasma": usado quando o usuário não existe, para que o tempo de
# resposta seja igual e não revele quais usernames existem.
_HASH_FANTASMA = gerar_hash_senha(secrets.token_urlsafe(16))


def fazer_login(usuario: str, senha: str) -> str:
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "acesso negado"
    if not usuario or len(usuario) > 150 or len(senha) > 1024:
        return "acesso negado"

    # Consulta parametrizada: o driver trata 'usuario' sempre como DADO,
    # nunca como parte do comando SQL. Isso elimina a SQL Injection.
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.execute(
            "SELECT password_hash FROM usuarios WHERE username = ?",
            (usuario,),
        )
        linha = cursor.fetchone()

    hash_armazenado = linha[0] if linha else _HASH_FANTASMA
    senha_ok = verificar_senha(senha, hash_armazenado)

    # Mensagem genérica: não diz se o erro foi no usuário ou na senha.
    if linha and senha_ok:
        return "acesso concedido"
    return "acesso negado"
