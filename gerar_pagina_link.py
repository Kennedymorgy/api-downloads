import html
import json
import os
import re
import unicodedata

CATALOGO_FILE = "catalogo.json"
INDEX_FILE = "index.html"
NOJEKYLL_FILE = ".nojekyll"

DEFAULT_INSTAGRAM = "https://instagram.com/"

PAGINA_JOGO_TEMPLATE = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{titulo_esc} • Acesso Rápido</title>
  <style>
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      font-family: Inter, system-ui, -apple-system, Segoe UI, Roboto, sans-serif;
      background:
        radial-gradient(circle at 20% 0%, rgba(59, 130, 246, 0.16), transparent 45%),
        radial-gradient(circle at 85% 15%, rgba(221, 42, 123, 0.14), transparent 45%),
        #090c12;
      color: #f4f7fb;
      min-height: 100vh;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 28px 16px;
    }}
    .card {{
      width: 100%;
      max-width: 460px;
      background: #121722;
      border: 1px solid rgba(255, 255, 255, 0.09);
      border-radius: 22px;
      padding: 26px 22px;
      box-shadow: 0 20px 50px rgba(0, 0, 0, 0.45);
      text-align: center;
    }}
    .tag {{
      display: inline-block;
      font-size: 11px;
      font-weight: 800;
      letter-spacing: 0.6px;
      text-transform: uppercase;
      color: #93c5fd;
      background: rgba(59, 130, 246, 0.14);
      border: 1px solid rgba(59, 130, 246, 0.3);
      padding: 5px 11px;
      border-radius: 999px;
      margin-bottom: 12px;
    }}
    h1 {{
      font-size: 25px;
      font-weight: 800;
      letter-spacing: -0.4px;
      margin-bottom: 8px;
    }}
    .sub {{
      color: #9aa5b9;
      font-size: 13.5px;
      line-height: 1.5;
      margin-bottom: 22px;
    }}
    .btns {{
      display: flex;
      flex-direction: column;
      gap: 11px;
    }}
    .btn-main {{
      display: block;
      text-decoration: none;
      color: #fff;
      font-weight: 700;
      font-size: 15px;
      padding: 15px 18px;
      border-radius: 14px;
      background: linear-gradient(135deg, #2563eb, #3b82f6);
      transition: transform 0.15s ease, filter 0.15s ease;
    }}
    .btn-sec {{
      display: block;
      text-decoration: none;
      color: #f4f7fb;
      font-weight: 700;
      font-size: 14px;
      padding: 14px 18px;
      border-radius: 14px;
      background: #182030;
      border: 1px solid rgba(255, 255, 255, 0.1);
      transition: transform 0.15s ease, background 0.15s ease;
    }}
    .btn-ig {{
      display: block;
      text-decoration: none;
      color: #fff;
      font-weight: 700;
      font-size: 14px;
      padding: 14px 18px;
      border-radius: 14px;
      background: linear-gradient(135deg, #f58529, #dd2a7b, #8134af);
      margin-top: 4px;
      transition: transform 0.15s ease, filter 0.15s ease;
    }}
    .btn-main:hover, .btn-sec:hover, .btn-ig:hover {{
      transform: translateY(-2px);
      filter: brightness(1.06);
    }}
    .nota {{
      margin-top: 18px;
      font-size: 12px;
      color: #8792a6;
      line-height: 1.5;
    }}
  </style>
</head>
<body>
  <main class="card">
    <span class="tag">Link Oficial</span>
    <h1>{titulo_esc}</h1>
    <p class="sub">Escolha uma opção abaixo para continuar ou acompanhar no Instagram.</p>

    <div class="btns">
      <a class="btn-main" href="{link1_esc}" target="_blank" rel="noopener noreferrer">
        Acessar Link de Download
      </a>
      {botao2_html}
      <a class="btn-ig" href="{ig_esc}" target="_blank" rel="noopener noreferrer">
        Seguir no Instagram
      </a>
    </div>

    <p class="nota">Se o encurtador pedir confirmação, siga as etapas da tela para abrir o destino.</p>
  </main>
</body>
</html>
"""

HOME_INDEX_TEMPLATE = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>K404 • Links</title>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: Inter, system-ui, -apple-system, Segoe UI, Roboto, sans-serif;
      background: #090c12;
      color: #f4f7fb;
      min-height: 100vh;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 28px 16px;
    }
    .box { width: 100%; max-width: 460px; }
    .topo { text-align: center; margin-bottom: 20px; }
    h1 { font-size: 25px; font-weight: 800; margin-bottom: 6px; }
    p { color: #9aa5b9; font-size: 13.5px; }
    .ig {
      display: block;
      text-align: center;
      text-decoration: none;
      color: #fff;
      font-weight: 700;
      font-size: 14px;
      padding: 14px 18px;
      border-radius: 14px;
      background: linear-gradient(135deg, #f58529, #dd2a7b, #8134af);
      margin-bottom: 14px;
    }
    .lista { display: flex; flex-direction: column; gap: 10px; }
    .item {
      display: block;
      text-decoration: none;
      color: #f4f7fb;
      background: #121722;
      border: 1px solid rgba(255, 255, 255, 0.09);
      padding: 14px 16px;
      border-radius: 14px;
      font-weight: 600;
      font-size: 14px;
      text-align: center;
    }
    .item:hover { background: #182030; }
  </style>
</head>
<body>
  <main class="box">
    <div class="topo">
      <h1>K404</h1>
      <p>Instagram & Links</p>
    </div>
    <a id="igLink" class="ig" href="#" target="_blank" rel="noopener noreferrer">Instagram</a>
    <div id="lista" class="lista"></div>
  </main>
  <script>
    fetch("./catalogo.json")
      .then((r) => r.json())
      .then((data) => {
        if (data.instagram) document.getElementById("igLink").href = data.instagram;
        const el = document.getElementById("lista");
        el.innerHTML = "";
        (data.paginas || []).forEach((p) => {
          const a = document.createElement("a");
          a.className = "item";
          a.href = "./" + p.slug + "/";
          a.textContent = p.nome;
          el.appendChild(a);
        });
      });
  </script>
</body>
</html>
"""


def gerar_slug(texto):
    normalizado = unicodedata.normalize("NFKD", texto or "")
    sem_acentos = "".join(c for c in normalizado if not unicodedata.combining(c))
    limpo = re.sub(r"[^a-zA-Z0-9]+", "-", sem_acentos.lower()).strip("-")
    return limpo[:50] or "link-jogo"


def carregar_catalogo():
    if os.path.exists(CATALOGO_FILE):
        with open(CATALOGO_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"instagram": DEFAULT_INSTAGRAM, "paginas": []}


def main():
    nome_jogo = os.getenv("NOME_JOGO", "").strip()
    link1 = os.getenv("LINK_1", "").strip()
    nome2 = os.getenv("NOME_2", "").strip()
    link2 = os.getenv("LINK_2", "").strip()
    slug_custom = os.getenv("SLUG_CUSTOM", "").strip()
    ig_env = os.getenv("IG_URL", "").strip()

    owner = os.getenv("REPO_OWNER", "SEU_USUARIO").strip()
    repo = os.getenv("REPO_NAME", "SEU_REPO").strip()

    if not nome_jogo or not link1:
        raise ValueError("Preencha 'nome_jogo' e 'link_encurtador' no Run workflow.")

    catalogo = carregar_catalogo()
    ig_url = ig_env or catalogo.get("instagram") or DEFAULT_INSTAGRAM
    catalogo["instagram"] = ig_url

    slug = gerar_slug(slug_custom if slug_custom else nome_jogo)
    pasta_slug = os.path.join(".", slug)
    os.makedirs(pasta_slug, exist_ok=True)

    botao2_html = ""
    if link2:
        texto_btn2 = nome2 if nome2 else "Link Alternativo"
        botao2_html = (
            f'<a class="btn-sec" href="{html.escape(link2, quote=True)}" '
            f'target="_blank" rel="noopener noreferrer">{html.escape(texto_btn2)}</a>'
        )

    pagina_html = PAGINA_JOGO_TEMPLATE.format(
        titulo_esc=html.escape(nome_jogo),
        link1_esc=html.escape(link1, quote=True),
        botao2_html=botao2_html,
        ig_esc=html.escape(ig_url, quote=True),
    )

    with open(os.path.join(pasta_slug, "index.html"), "w", encoding="utf-8") as f:
        f.write(pagina_html)

    paginas_atuais = [p for p in catalogo.get("paginas", []) if p.get("slug") != slug]
    paginas_atuais.insert(0, {"nome": nome_jogo, "slug": slug})
    catalogo["paginas"] = paginas_atuais[:30]

    with open(CATALOGO_FILE, "w", encoding="utf-8") as f:
        json.dump(catalogo, f, ensure_ascii=False, indent=2)

    with open(INDEX_FILE, "w", encoding="utf-8") as f:
        f.write(HOME_INDEX_TEMPLATE)

    if not os.path.exists(NOJEKYLL_FILE):
        with open(NOJEKYLL_FILE, "w", encoding="utf-8") as f:
            f.write("")

    url_limpa = f"https://{owner}.github.io/{repo}/{slug}/"
    print("=" * 60)
    print(f"PÁGINA CRIADA: {nome_jogo}")
    print(f"URL LIMPA PARA COLAR NO YT: {url_limpa}")
    print("=" * 60)


if __name__ == "__main__":
    main()
