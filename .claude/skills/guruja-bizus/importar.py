"""Importa um bizu do Guruja capturado por capturar.js.

Uso (na raiz do projeto):
  python -I .claude/skills/guruja-bizus/importar.py <tool-result> "<Matéria>" "<origem>"

<tool-result> é o arquivo que a ferramenta do navegador gravou em tool-results/ com o
retorno de capturar.js. O script tira o HTML de lá, confere que o SHA-256 do texto no
disco é o mesmo calculado na página (cópia idêntica) e chama
`sistema/gerar.py --importar-html`. Se o hash não bater, nada é gravado.
"""
import hashlib
import html.parser
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
LIXO = re.compile(r"[\s ​️]+")


class Texto(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.partes, self.pular = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self.pular += 1

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self.pular -= 1

    def handle_data(self, d):
        if not self.pular:
            self.partes.append(d)


def capturado(arquivo: Path) -> dict:
    dados = json.loads(arquivo.read_text(encoding="utf-8"))
    for item in dados if isinstance(dados, list) else [dados]:
        t = item.get("text", "") if isinstance(item, dict) else ""
        if '"html"' in t and "{" in t:
            return json.loads(t[t.find("{"):t.rfind("}") + 1])
    sys.exit("Não achei o retorno de capturar.js nesse arquivo.")


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    arq, materia, origem = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
    d = capturado(arq)
    p = Texto()
    p.feed(d["html"])
    h = hashlib.sha256(LIXO.sub("", "".join(p.partes)).encode("utf-8")).hexdigest()
    if h != d["hash"]:
        sys.exit(f"Hash diferente (página {d['hash']}, disco {h}): nada foi importado.")
    print(f"HASH_OK · {d.get('imgs', 0)} imagem(ns) · {d.get('tables', 0)} tabela(s)")
    with tempfile.TemporaryDirectory() as tmp:
        f = Path(tmp) / "bizu.html"
        f.write_text(d["html"], encoding="utf-8")
        r = subprocess.run([sys.executable, str(RAIZ / "sistema" / "gerar.py"),
                            "--importar-html", materia, str(f), "--origem", origem],
                           cwd=RAIZ, capture_output=True, text=True, encoding="utf-8")
    saida = r.stdout + r.stderr
    for linha in saida.splitlines():
        if linha.startswith(("Parte salva", "  - ")) or "Erro" in linha or "aviso" in linha:
            print(linha)
    if r.returncode:
        print(saida[-2000:])
        sys.exit(r.returncode)


if __name__ == "__main__":
    main()
