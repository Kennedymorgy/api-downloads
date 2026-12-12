import html
import json
import os
import re
import unicodedata

# 🔒 LINK PERMANENTE DO INSTAGRAM (altere aqui se um dia quiser mudar)
INSTAGRAM_PERMANENTE = "https://instagram.com/SEU_INSTAGRAM_AQUI"

PASTA_DADOS = "links_data"
NOJEKYLL_FILE = ".nojekyll"
ULTIMO_LINK_FILE = "ultimo_link.txt"

PAGINA_TEMPLATE = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{titulo_esc} • Links</title>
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
      max-width: 440px;
      background: #121722;
      border: 1px solid rgba(255, 255, 255, 0.09);
      border-radius: 22px;
      padding: 26px 22px;
      box-shadow: 0 20px 50px rgba(0, 0, 0, 0.45);
      text-align: center;
    }}
    h1 {{
      font-size: 24px;
      font-weight: 800;
      letter-spacing: -0.4px;
      margin-bottom: 18px;
    }}
    .lista {{
      display: flex;
      flex-direction: column;
      gap: 11px;
    }}
    .btn-link {{
      display: block;
      text-decoration: none;
      color: #fff;
      font-weight: 700;
      font-size: 14.5px;
      padding: 15px 18px;
      border-radius: 14px;
      background: linear-gradient(135deg, #2563eb, #3b82f6);
      transition: transform 0.15s ease, filter 0.15s ease;
    }}
    .btn-ig {{
      display: block;
      text-decoration: none;
      color: #fff;
      font-weight: 700;
      font-size: 14.5px;
      padding: 14px 18px;
      border-radius: 14px;
      background: linear-gradient(135deg, #f58529, #dd2a7b, #8134af);
      margin-top: 4px;
      transition: transform 0.15s ease, filter 0.15s ease;
    }}
    .btn-link:hover, .btn-ig:hover {{
      transform: translateY(-2px);
      filter: brightness(1.06);
    }}
  </style>
</head>
<body>
  <main class="card">
    <h1>{titulo_esc}</h1>
    <div class="lista">
      {botoes_links_html}
      <a class="btn-ig" href="{ig_esc}" target="_blank" rel="noopener noreferrer">
        Instagram
      </a>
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
            f'<a class="btn-link" href="{html.escape(item["url"], quote=True)}" '
            f'target="_blank" rel="noopener noreferrer">{html.escape(label)}</a>'
        )

    pagina_final = PAGINA_TEMPLATE.format(
        titulo_esc=html.escape(nome_jogo),
        botoes_links_html="\n      ".join(botoes_html),
        ig_esc=html.escape(INSTAGRAM_PERMANENTE, quote=True),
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
