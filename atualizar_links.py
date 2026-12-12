import json
import os

ARQUIVO_LINKS = "links.json"
ARQUIVO_HTML = "index.html"
ARQUIVO_NOJEKYLL = ".nojekyll"

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>K404 • Links</title>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: Inter, system-ui, -apple-system, Segoe UI, Roboto, sans-serif;
      background: #0b0e14;
      color: #f3f6fb;
      min-height: 100vh;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 28px 16px;
    }
    .box { width: 100%; max-width: 480px; }
    .topo { text-align: center; margin-bottom: 22px; }
    h1 { font-size: 26px; font-weight: 800; margin-bottom: 6px; }
    p { color: #9aa4b8; font-size: 14px; }
    .ig-btn {
      display: block;
      text-align: center;
      text-decoration: none;
      color: #fff;
      font-weight: 700;
      font-size: 15px;
      padding: 14px 18px;
      border-radius: 14px;
      background: linear-gradient(135deg, #f58529, #dd2a7b, #8134af);
      margin-bottom: 18px;
    }
    .lista { display: flex; flex-direction: column; gap: 10px; }
    .link-btn {
      display: block;
      text-decoration: none;
      color: #f3f6fb;
      background: #141a26;
      border: 1px solid rgba(255, 255, 255, 0.09);
      padding: 15px 18px;
      border-radius: 14px;
      font-weight: 600;
      font-size: 14px;
      text-align: center;
      transition: background 0.15s ease, border-color 0.15s ease;
    }
    .link-btn:hover {
      background: #1b2333;
      border-color: rgba(255, 255, 255, 0.22);
    }
  </style>
</head>
<body>
  <main class="box">
    <div class="topo">
      <h1 id="titulo">K404</h1>
      <p id="subtitulo">Instagram & Links</p>
    </div>

    <a id="igLink" class="ig-btn" href="#" target="_blank" rel="noopener noreferrer">
      Instagram
    </a>

    <div id="listaLinks" class="lista"></div>
  </main>

  <script>
    fetch("./links.json")
      .then((res) => res.json())
      .then((data) => {
        if (data.titulo) {
          document.getElementById("titulo").textContent = data.titulo;
          document.title = data.titulo;
        }
        if (data.subtitulo) {
          document.getElementById("subtitulo").textContent = data.subtitulo;
        }
        if (data.instagram) {
          document.getElementById("igLink").href = data.instagram;
        }

        const container = document.getElementById("listaLinks");
        container.innerHTML = "";

        (data.links || []).forEach((item) => {
          if (!item.url) return;
          const a = document.createElement("a");
          a.className = "link-btn";
          a.href = item.url;
          a.target = "_blank";
          a.rel = "noopener noreferrer";
          a.textContent = item.nome || item.url;
          container.appendChild(a);
        });
      })
      .catch(() => {
        document.getElementById("listaLinks").innerHTML =
          '<span class="link-btn">Erro ao carregar links.json</span>';
      });
  </script>
</body>
</html>
"""


def carregar_dados():
    if os.path.exists(ARQUIVO_LINKS):
        with open(ARQUIVO_LINKS, "r", encoding="utf-8") as f:
            return json.load(f)
    return {
        "titulo": "K404",
        "subtitulo": "Instagram & Links",
        "instagram": "https://instagram.com/",
        "links": [],
    }


def main():
    ig_url = os.getenv("IG_URL", "").strip()
    link_nome = os.getenv("LINK_NOME", "").strip()
    link_url = os.getenv("LINK_URL", "").strip()
    modo = os.getenv("MODO_ACAO", "adicionar").strip().lower()

    dados = carregar_dados()

    if ig_url:
        dados["instagram"] = ig_url

    if modo == "limpar":
        dados["links"] = []
    elif link_url:
        novo_item = {
            "nome": link_nome if link_nome else link_url,
            "url": link_url,
        }
        if modo == "substituir":
            dados["links"] = [novo_item]
        else:
            links_atuais = [x for x in dados.get("links", []) if x.get("url") != link_url]
            dados["links"] = [novo_item] + links_atuais

    with open(ARQUIVO_LINKS, "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=2)

    with open(ARQUIVO_HTML, "w", encoding="utf-8") as f:
        f.write(HTML_TEMPLATE)

    if not os.path.exists(ARQUIVO_NOJEKYLL):
        with open(ARQUIVO_NOJEKYLL, "w", encoding="utf-8") as f:
            f.write("")

    print(f"OK! Total de links ativos: {len(dados.get('links', []))}")


if __name__ == "__main__":
    main()
