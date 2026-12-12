import html
import json
import os
import re
import unicodedata

# 🔒 DADOS PERMANENTES DO INSTAGRAM (altere aqui quando quiser)
INSTAGRAM_PERMANENTE = "https://instagram.com/SEU_INSTAGRAM_AQUI"
INSTAGRAM_HANDLE = "@seu_instagram"
# Coloque o link direto da sua foto real (ex: link raw do GitHub ou foto hospedada).
# Se deixar vazio, ele mostra um avatar inicial automático com as cores do IG.
FOTO_PERFIL_IG = ""

PASTA_DADOS = "links_data"
NOJEKYLL_FILE = ".nojekyll"
ULTIMO_LINK_FILE = "ultimo_link.txt"

ICONE_DOWNLOAD_SVG = """<svg class="dl-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
  <path d="M12 3v12"></path>
  <path d="m7 10 5 5 5-5"></path>
  <path d="M5 21h14"></path>
</svg>"""

PAGINA_TEMPLATE = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{titulo_esc} • Download</title>
  <style>
    * {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }}

    body {{
      font-family: Inter, system-ui, -apple-system, Segoe UI, Roboto, sans-serif;
      min-height: 100vh;
      background:
        radial-gradient(circle at 50% -10%, rgba(221, 42, 123, 0.22), transparent 45%),
        radial-gradient(circle at 50% 110%, rgba(37, 99, 235, 0.24), transparent 50%),
        #07090f;
      color: #f8fafc;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 32px 18px;
      perspective: 1000px;
    }}

    .stage {{
      width: 100%;
      max-width: 430px;
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 22px;
      background: transparent;
      border: none;
      box-shadow: none;
    }}

    /* Topo: Instagram em cima com foto real e cor */
    .ig-top-btn {{
      width: 100%;
      display: flex;
      align-items: center;
      gap: 14px;
      text-decoration: none;
      color: #ffffff;
      padding: 12px 16px;
      border-radius: 20px;
      background: linear-gradient(135deg, #f58529 0%, #dd2a7b 52%, #8134af 100%);
      box-shadow:
        0 7px 0 #581c87,
        0 16px 32px rgba(221, 42, 123, 0.35),
        inset 0 1px 1px rgba(255, 255, 255, 0.45);
      transform: translateY(0) translateZ(0);
      transition: transform 0.14s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.14s ease, filter 0.14s ease;
    }}

    .ig-top-btn:hover {{
      transform: translateY(-3px) rotateX(3deg);
      filter: brightness(1.05);
      box-shadow:
        0 10px 0 #581c87,
        0 22px 38px rgba(221, 42, 123, 0.45),
        inset 0 1px 1px rgba(255, 255, 255, 0.55);
    }}

    .ig-top-btn:active {{
      transform: translateY(5px);
      box-shadow:
        0 2px 0 #581c87,
        0 6px 14px rgba(221, 42, 123, 0.25),
        inset 0 2px 4px rgba(0, 0, 0, 0.25);
    }}

    .ig-ring {{
      width: 52px;
      height: 52px;
      border-radius: 50%;
      padding: 3px;
      background: linear-gradient(45deg, #ffdc80, #f56040, #c13584, #833ab4);
      box-shadow: 0 4px 12px rgba(0, 0, 0, 0.35);
      flex-shrink: 0;
      display: flex;
      align-items: center;
      justify-content: center;
    }}

    .ig-avatar-wrap {{
      width: 100%;
      height: 100%;
      border-radius: 50%;
      overflow: hidden;
      background: #18181b;
      display: flex;
      align-items: center;
      justify-content: center;
      font-weight: 900;
      font-size: 18px;
      color: #fff;
    }}

    .ig-avatar-wrap img {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      display: block;
    }}

    .ig-meta {{
      display: flex;
      flex-direction: column;
      text-align: left;
      line-height: 1.25;
    }}

    .ig-label {{
      font-size: 16px;
      font-weight: 800;
      letter-spacing: -0.2px;
      text-shadow: 0 2px 4px rgba(0, 0, 0, 0.35);
    }}

    .ig-sub {{
      font-size: 12.5px;
      font-weight: 600;
      color: rgba(255, 255, 255, 0.9);
    }}

    /* Título solto direto na tela */
    .game-title {{
      font-size: 28px;
      font-weight: 900;
      text-align: center;
      letter-spacing: -0.6px;
      line-height: 1.15;
      color: #ffffff;
      text-shadow:
        0 2px 0 rgba(0, 0, 0, 0.8),
        0 10px 25px rgba(59, 130, 246, 0.28);
      margin-top: 2px;
    }}

    /* Botões de download em 3D */
    .links-3d {{
      width: 100%;
      display: flex;
      flex-direction: column;
      gap: 15px;
    }}

    .btn-3d {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      text-decoration: none;
      color: #ffffff;
      font-weight: 800;
      font-size: 15px;
      padding: 16px 20px;
      border-radius: 18px;
      background: linear-gradient(180deg, #3b82f6 0%, #2563eb 100%);
      box-shadow:
        0 7px 0 #153e90,
        0 15px 28px rgba(37, 99, 235, 0.35),
        inset 0 1.5px 1px rgba(255, 255, 255, 0.42);
      transform: translateY(0);
      transition: transform 0.14s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.14s ease, filter 0.14s ease;
    }}

    .btn-3d:nth-child(2) {{
      background: linear-gradient(180deg, #22c55e 0%, #16a34a 100%);
      box-shadow:
        0 7px 0 #14532d,
        0 15px 28px rgba(22, 163, 74, 0.28),
        inset 0 1.5px 1px rgba(255, 255, 255, 0.4);
    }}

    .btn-3d:nth-child(2):hover {{
      box-shadow:
        0 10px 0 #14532d,
        0 20px 34px rgba(22, 163, 74, 0.38),
        inset 0 1.5px 1px rgba(255, 255, 255, 0.5);
    }}

    .btn-3d:nth-child(2):active {{
      box-shadow:
        0 2px 0 #14532d,
        0 6px 12px rgba(22, 163, 74, 0.2),
        inset 0 2px 4px rgba(0, 0, 0, 0.25);
    }}

    .btn-3d:nth-child(3) {{
      background: linear-gradient(180deg, #8b5cf6 0%, #7c3aed 100%);
      box-shadow:
        0 7px 0 #4c1d95,
        0 15px 28px rgba(124, 58, 237, 0.3),
        inset 0 1.5px 1px rgba(255, 255, 255, 0.4);
    }}

    .btn-3d:nth-child(3):hover {{
      box-shadow:
        0 10px 0 #4c1d95,
        0 20px 34px rgba(124, 58, 237, 0.4),
        inset 0 1.5px 1px rgba(255, 255, 255, 0.5);
    }}

    .btn-3d:nth-child(3):active {{
      box-shadow:
        0 2px 0 #4c1d95,
        0 6px 12px rgba(124, 58, 237, 0.2),
        inset 0 2px 4px rgba(0, 0, 0, 0.25);
    }}

    .btn-3d:hover {{
      transform: translateY(-3px);
      filter: brightness(1.06);
      box-shadow:
        0 10px 0 #153e90,
        0 20px 34px rgba(37, 99, 235, 0.45),
        inset 0 1.5px 1px rgba(255, 255, 255, 0.5);
    }}

    .btn-3d:active {{
      transform: translateY(5px);
      box-shadow:
        0 2px 0 #153e90,
        0 6px 12px rgba(37, 99, 235, 0.22),
        inset 0 2px 4px rgba(0, 0, 0, 0.25);
    }}

    .btn-label {{
      text-align: left;
      text-shadow: 0 2px 3px rgba(0, 0, 0, 0.35);
    }}

    .dl-badge {{
      width: 36px;
      height: 36px;
      border-radius: 11px;
      background: rgba(0, 0, 0, 0.24);
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
      box-shadow: inset 0 1px 1px rgba(255, 255, 255, 0.25);
    }}

    .dl-icon {{
      width: 19px;
      height: 19px;
    }}
  </style>
</head>
<body>
  <main class="stage">
    <a class="ig-top-btn" href="{ig_esc}" target="_blank" rel="noopener noreferrer">
      <span class="ig-ring">
        <span class="ig-avatar-wrap">
          {ig_foto_html}
        </span>
      </span>
      <span class="ig-meta">
        <span class="ig-label">Instagram</span>
        <span class="ig-sub">{handle_esc}</span>
      </span>
    </a>

    <h1 class="game-title">{titulo_esc}</h1>

    <div class="links-3d">
      {botoes_links_html}
    </div>
  </main>
</body>
</html>
"""


def criar_slug(texto):
    norm = unicodedata.normalize("NFKD", texto or "")
    sem_acentos = "".join(c for c in norm if not unicodedata.combining(c))
    limpo = re.sub(r"[^a-zA-Z0-9]+", "-", sem_acentos.lower()).strip("-")
    return limpo[:50] or "link-jogo"


def montar_foto_ig_html():
    inicial = (INSTAGRAM_HANDLE.lstrip("@")[:1] or "K").upper()
    if FOTO_PERFIL_IG.strip():
        foto_esc = html.escape(FOTO_PERFIL_IG.strip(), quote=True)
        return (
            f'<img src="{foto_esc}" alt="Instagram" '
            f'onerror="this.remove(); this.parentElement.textContent=\'{html.escape(inicial)}\';" />'
        )
    return html.escape(inicial)


def escrever_resumo_github(nome_jogo, url_limpa, arquivo_json, qtd_links):
    summary_path = os.getenv("GITHUB_STEP_SUMMARY", "").strip()
    if not summary_path:
        return

    md = (
        f"## Página Criada com Sucesso\n\n"
        f"- **Jogo:** {nome_jogo}\n"
        f"- **URL Limpa para o YouTube:** `{url_limpa}`\n"
        f"- **Opções de link salvas:** {qtd_links}\n"
        f"- **Arquivo para renovar depois:** `{arquivo_json}`\n"
    )
    with open(summary_path, "a", encoding="utf-8") as f:
        f.write(md)


def main():
    nome_jogo = os.getenv("NOME_JOGO", "").strip()
    raw_links = [
        os.getenv("LINK_1", "").strip(),
        os.getenv("LINK_2", "").strip(),
        os.getenv("LINK_3", "").strip(),
    ]
    urls_validas = [u for u in raw_links if u]

    owner = os.getenv("REPO_OWNER", "Kennedymorgy").strip()
    repo = os.getenv("REPO_NAME", "api-downloads").strip()

    if not nome_jogo or not urls_validas:
        raise ValueError("Preencha 'nome_jogo' e pelo menos 'link_1'.")

    os.makedirs(PASTA_DADOS, exist_ok=True)
    slug = criar_slug(nome_jogo)

    arquivo_json = os.path.join(PASTA_DADOS, f"{slug}.json")
    dados = {
        "nome_jogo": nome_jogo,
        "slug": slug,
        "instagram": INSTAGRAM_PERMANENTE,
        "foto_instagram": FOTO_PERFIL_IG,
        "links": [
            {"opcao": idx, "nome": f"Opção {idx}", "url": url}
            for idx, url in enumerate(urls_validas, 1)
        ],
    }
    with open(arquivo_json, "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=2)

    botoes_html = []
    for item in dados["links"]:
        label = f"{nome_jogo} • Opção {item['opcao']}"
        botoes_html.append(
            f'<a class="btn-3d" href="{html.escape(item["url"], quote=True)}" '
            f'target="_blank" rel="noopener noreferrer">'
            f'<span class="btn-label">{html.escape(label)}</span>'
            f'<span class="dl-badge">{ICONE_DOWNLOAD_SVG}</span>'
            f'</a>'
        )

    pagina_final = PAGINA_TEMPLATE.format(
        titulo_esc=html.escape(nome_jogo),
        ig_esc=html.escape(INSTAGRAM_PERMANENTE, quote=True),
        handle_esc=html.escape(INSTAGRAM_HANDLE),
        ig_foto_html=montar_foto_ig_html(),
        botoes_links_html="\n      ".join(botoes_html),
    )

    pasta_slug = os.path.join(".", slug)
    os.makedirs(pasta_slug, exist_ok=True)
    with open(os.path.join(pasta_slug, "index.html"), "w", encoding="utf-8") as f:
        f.write(pagina_final)

    if not os.path.exists(NOJEKYLL_FILE):
        with open(NOJEKYLL_FILE, "w", encoding="utf-8") as f:
            f.write("")

    url_limpa = f"https://{owner}.github.io/{repo}/{slug}/"
    with open(ULTIMO_LINK_FILE, "w", encoding="utf-8") as f:
        f.write(url_limpa + "\n")

    escrever_resumo_github(nome_jogo, url_limpa, arquivo_json, len(urls_validas))

    print("\n" + "=" * 68)
    print(f"JOGO: {nome_jogo}")
    print(f"URL LIMPA GERADA: {url_limpa}")
    print(f"ARQUIVO NA PASTA: {arquivo_json}")
    print("=" * 68 + "\n")


if __name__ == "__main__":
    main()
