"""Cópia dos posts do Instagram na Página "KN Casa de Integração" do Facebook.

Chamado pelo publish_ig.py logo depois de cada publicação no Instagram.
Nunca atrapalha o Instagram: qualquer falha aqui fica registrada em
post["facebook"] e o robô segue.

Só funciona quando a chave IG_TOKEN tiver a permissão pages_manage_posts
(além de pages_show_list e pages_read_engagement). Enquanto ela não existir,
o post fica marcado como "aguardando permissão" e nada é enviado.

  imagem    -> foto na Página, com a legenda
  carrossel -> post com várias fotos; os cartões em vídeo entram como imagem
               (um quadro do vídeo), porque o Facebook não mistura fotos e
               vídeos no mesmo post
  reels     -> vídeo na Página, com a legenda
  story     -> story da Página (imagem ou vídeo)
"""
import json, os, subprocess, tempfile, time, urllib.request, urllib.parse, uuid
from datetime import datetime, timezone

API = "https://graph.facebook.com/v21.0"
SITE = "https://kncasadeintegracao.com"
NOME_PAGINA = "KN Casa de Integra"
CHAMADA_IG = "Para agendar, fale com a KN pelo link da bio."
CHAMADA_FB = ("Para agendar, fale com a Kika, nossa assistente virtual: "
              "https://kncasadeintegracao.com/?kika")

_cache = {}


class ErroFB(Exception):
    pass


def _req(method, path, token, files=None, headers=None, **params):
    params["access_token"] = token
    u = path if path.startswith("http") else f"{API}/{path}"
    if method == "GET":
        req = urllib.request.Request(f"{u}?{urllib.parse.urlencode(params)}")
    elif files:
        limite = uuid.uuid4().hex
        corpo = b""
        for k, v in params.items():
            corpo += (f"--{limite}\r\nContent-Disposition: form-data; name=\"{k}\"\r\n\r\n{v}\r\n").encode()
        for k, (nome, dados, tipo) in files.items():
            corpo += (f"--{limite}\r\nContent-Disposition: form-data; name=\"{k}\"; filename=\"{nome}\"\r\n"
                      f"Content-Type: {tipo}\r\n\r\n").encode() + dados + b"\r\n"
        corpo += f"--{limite}--\r\n".encode()
        req = urllib.request.Request(u, data=corpo, method="POST",
                                     headers={"Content-Type": f"multipart/form-data; boundary={limite}"})
    else:
        req = urllib.request.Request(u, data=urllib.parse.urlencode(params).encode(), method="POST",
                                     headers=headers or {})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise ErroFB(f"{path[:60]}: {e.read().decode()[:400]}")


def pagina(token_usuario):
    """(id, token da Página) ou None, se ainda não houver permissão."""
    if "pagina" in _cache:
        return _cache["pagina"]
    _cache["pagina"] = None
    try:
        perms = _req("GET", "me/permissions", token_usuario).get("data", [])
        ok = {p["permission"] for p in perms if p.get("status") == "granted"}
    except ErroFB:
        return None
    if "pages_manage_posts" not in ok:
        return None
    contas = _req("GET", "me/accounts", token_usuario, fields="id,name,access_token").get("data", [])
    alvo = os.environ.get("FB_PAGE_ID")
    for c in contas:
        if (alvo and c["id"] == alvo) or (not alvo and NOME_PAGINA.lower() in c.get("name", "").lower()):
            _cache["pagina"] = (c["id"], c["access_token"])
            break
    return _cache["pagina"]


def _url(p):
    return p if p.startswith("http") else f"{SITE}/{p.lstrip('/')}"


def _video(p):
    return p.lower().endswith((".mp4", ".mov"))


def texto(legenda):
    return (legenda or "").replace(CHAMADA_IG, CHAMADA_FB)


def _quadro(caminho):
    """Um quadro do vídeo (no meio), como JPG, para entrar num post de fotos."""
    local = caminho if os.path.exists(caminho) else None
    if not local:
        raise ErroFB(f"vídeo não encontrado no repositório: {caminho}")
    dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                          "default=nw=1:nk=1", local], capture_output=True, text=True).stdout.strip()
    meio = max(float(dur or 2) / 2, 0)
    out = os.path.join(tempfile.mkdtemp(), "quadro.jpg")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{meio:.2f}", "-i", local,
                    "-frames:v", "1", "-q:v", "2", out], check=True)
    return open(out, "rb").read()


def _foto_oculta(pid, tok, item):
    if _video(item):
        r = _req("POST", f"{pid}/photos", tok, files={"source": ("quadro.jpg", _quadro(item), "image/jpeg")},
                 published="false")
    else:
        r = _req("POST", f"{pid}/photos", tok, url=_url(item), published="false")
    return r["id"]


def _story_video(pid, tok, item):
    ini = _req("POST", f"{pid}/video_stories", tok, upload_phase="start")
    vid, destino = ini["video_id"], ini["upload_url"]
    req = urllib.request.Request(destino, data=b"", method="POST",
                                 headers={"Authorization": f"OAuth {tok}", "file_url": _url(item)})
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            json.load(r)
    except urllib.error.HTTPError as e:
        raise ErroFB(f"upload do story: {e.read().decode()[:300]}")
    for _ in range(30):
        try:
            return _req("POST", f"{pid}/video_stories", tok, upload_phase="finish", video_id=vid)
        except ErroFB as e:
            if "processing" not in str(e).lower():
                raise
            time.sleep(10)
    raise ErroFB("o Facebook não terminou de processar o story")


def publicar(post, token_usuario):
    """Publica a cópia na Página e devolve o registro para post["facebook"]."""
    agora = datetime.now(timezone.utc).astimezone().strftime("%Y-%m-%d %H:%M")
    if post.get("facebook_pular"):
        return {"status": "pulado"}
    pg = pagina(token_usuario)
    if not pg:
        return {"status": "aguardando permissão"}
    pid, tok = pg
    tipo, leg = post["tipo"], texto(post.get("legenda"))
    if tipo == "imagem":
        r = _req("POST", f"{pid}/photos", tok, url=_url(post["imagem"]), message=leg)
    elif tipo == "carrossel":
        ids = []
        for i in post["imagens"]:
            try:
                ids.append(_foto_oculta(pid, tok, i))
            except (ErroFB, OSError, subprocess.CalledProcessError, ValueError):
                if not _video(i):
                    raise  # foto que falha é erro de verdade; cartão em vídeo sem quadro fica de fora
        if not ids:
            raise ErroFB("nenhum cartão do carrossel pôde ir para o Facebook")
        r = _req("POST", f"{pid}/feed", tok, message=leg,
                 attached_media=json.dumps([{"media_fbid": i} for i in ids]))
    elif tipo == "reels":
        r = _req("POST", f"{pid}/videos", tok, file_url=_url(post["video"]), description=leg)
    elif tipo == "story":
        if _video(post["midia"]):
            r = _story_video(pid, tok, post["midia"])
        else:
            foto = _req("POST", f"{pid}/photos", tok, url=_url(post["midia"]), published="false")["id"]
            r = _req("POST", f"{pid}/photo_stories", tok, photo_id=foto)
    else:
        return {"status": "não se aplica"}
    return {"status": "publicado", "id": r.get("post_id") or r.get("id"), "publicado_em": agora}


def listar_paginas(token_usuario):
    """Para o modo teste: as Páginas que a chave enxerga (sem os tokens)."""
    try:
        contas = _req("GET", "me/accounts", token_usuario, fields="id,name,tasks").get("data", [])
        return [{"id": c["id"], "nome": c.get("name"), "tarefas": c.get("tasks")} for c in contas]
    except ErroFB as e:
        return "não consultado: " + str(e)[:200]
