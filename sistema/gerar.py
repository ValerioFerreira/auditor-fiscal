#!/usr/bin/env python3
"""Gera o sistema de leitura da base ESTUDOS a partir dos arquivos .md.

Uso (na raiz do projeto):
    python sistema/gerar.py              gera o site (site/index.html) e a cópia da página privada
    python sistema/gerar.py --servir     gera e serve o site em http://localhost:8765/
    python sistema/gerar.py --verificar  só confere a base (referências e formatação)
    python sistema/gerar.py --questoes-pendentes ["Matéria"]
                                         mostra só o texto dos temas ainda sem questões turbo
    python sistema/gerar.py --cobrir "<Matéria>/Questões Turbo/<tema>.md" [...]
                                         registra que as questões do tema cobrem o texto atual
    python sistema/gerar.py --questoes-pendentes --me ["Matéria"]
    python sistema/gerar.py --cobrir "<Matéria>/Questões Múltipla Escolha/<tema>.md" [...]
                                         o mesmo para as questões de múltipla escolha
    python sistema/gerar.py --importar-html "<Matéria>" <arquivo.html> [--origem "<endereço | título>"]
                                         salva o HTML (ex.: resumo lido no Guruja) como a próxima
                                         parte do resumo sintético e registra a origem em
                                         _CONTROLE/guruja.md

Não depende de nenhum pacote externo. Mantenha o código compatível com Python 3.9: o build da
Vercel (vercel.json) roda este script com o python3 da imagem de build. A ordem das matérias e
dos temas vem de ESTUDOS/_CONTROLE/assuntos-estudados.md; o que não estiver lá entra em ordem
alfabética.

Além do texto de cada tema, o gerador monta, por matéria:
- o resumo geral (todos os temas em sequência, dividido em páginas de tamanho fixo);
- o mapa mental de cada tema (seção "## Mapa mental", que sai do texto do tema);
- o resumo sintético (arquivos .txt/.md da pasta "Resumo Sintético", na ordem dos números): o
  texto entra como está; só a numeração dos títulos ("1.", "1.1") é refeita na exibição, em
  sequência única na matéria inteira (ver `renumerar`).

A data da última leitura de cada disciplina (o Lido mais recente) é calculada no navegador, a
partir das leituras que o próprio leitor marcou.

Com --servir, o site aberto em http://localhost:8765/ também recebe novas partes do resumo
sintético (formulário da aba "Resumo sintético"): um .docx (convertido em .md com a mesma
formatação) ou texto colado (.txt), salvos sem alteração no conteúdo como a próxima parte da
matéria; em seguida o site é gerado de novo.

Questões turbo: cada tema pode ter um arquivo de questões de Certo/Errado com o mesmo nome, na
pasta "Questões Turbo" da matéria (ver a seção "Questões turbo"). A linha "cobertura" desse
arquivo guarda o hash de cada seção do tema quando as questões foram feitas; assim, só o texto
novo ou alterado precisa ser lido para fazer questões novas (--questoes-pendentes).
Questões de múltipla escolha (CEBRASPE e FGV): mesmo esquema, na pasta "Questões Múltipla
Escolha" da matéria (ver a seção "Questões de múltipla escolha").

Também com --servir, o administrador (botão "Entrar", no alto à direita) edita os temas e as
partes do resumo sintético direto no site. O servidor confere o login, converte o texto editado
de volta em Markdown (só os blocos alterados; os outros ficam exatamente como estavam no
arquivo), guarda a versão anterior em edicoes-anteriores/ e gera o site de novo. Ver a seção
"Edição pelo site". Na página Escrever, a verificação ortográfica é feita pelo servidor, com
sistema/ortografia.py e o dicionário de sistema/dicionario/.
"""
from __future__ import annotations

import base64
import difflib
import functools
import hashlib
import hmac
import html
import html.parser
import http.server
import json
import math
import os
import posixpath
import re
import sys
import threading
import time
import unicodedata
from datetime import date, datetime
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

PASTA_SISTEMA = Path(__file__).resolve().parent
RAIZ = PASTA_SISTEMA.parent
BASE = RAIZ / "ESTUDOS"
MODELO = PASTA_SISTEMA / "modelo.html"
PASTA_SITE = RAIZ / "site"
SAIDA_SITE = PASTA_SITE / "index.html"
SAIDA_PAGINA_PRIVADA = PASTA_SISTEMA / "pagina-privada" / "Estudos.html"
# os dados da página privada vão à parte: o serviço limita o HTML a 16 MiB
SAIDA_DADOS_PRIVADA = SAIDA_PAGINA_PRIVADA.with_name("dados.js")
PORTA_LOCAL = 8765
MARCADOR_DADOS = "__DADOS_JSON__"

CONTROLE = "_CONTROLE"
ORDEM_CONTROLE = ["diario-de-estudos", "assuntos-estudados", "pendencias", "alteracoes"]
PASTA_SINTETICO = "Resumo Sintético"
ARQUIVO_AULAS = "aulas-estrategia"  # _CONTROLE/aulas-estrategia.md: aba "Por aula"
PASTA_QUESTOES = "Questões Turbo"
PASTA_QUESTOES_ME = "Questões Múltipla Escolha"
PASTA_FIXACAO = "Feature Fixação"  # página "Fixação em detalhes" (ver carregar_fixacao)
PASTAS_ESPECIAIS = (PASTA_SINTETICO, PASTA_QUESTOES, PASTA_QUESTOES_ME,
                    PASTA_FIXACAO)  # dentro da matéria, mas não são temas
ROTA_RELATO = "/__estudos/relato"
# Conta (login com Google + dados no Neon). Valores públicos, não segredos: vêm das variáveis
# de ambiente ESTUDOS_GOOGLE_CLIENT_ID e ESTUDOS_NEON_API ou do arquivo sistema/conta.json.
CONTA_JSON = PASTA_SISTEMA / "conta.json"  # questão reportada pelo site (com --servir)
RELATOS = RAIZ / "ENTRADA" / "questoes-relatadas.md"
ROTA_SINTETICO = "/__estudos/sintetico"
LIMITE_SINTETICO = 40_000_000  # bytes por parte enviada pelo site (.docx vem em base64)
# Edição pelo site (administrador). A senha não fica guardada em lugar nenhum: só o resultado do
# PBKDF2-SHA256 com sal (iterações, sal, resultado), conferido pelo servidor local.
ADMIN_USUARIO = "ADM"
ADMIN_SENHA = (300000, "5da2aa2d662a966bbdcf52bef519be65",
               "e5906edc3ea40b336ce23600a446b1e3cfd0441d14cb97781df8b0eeb01f907c")
SESSAO_DIAS = 30  # o login vale neste navegador até "Sair" ou por 30 dias
ROTA_ENTRAR, ROTA_SESSAO = "/__estudos/entrar", "/__estudos/sessao"
ROTA_FONTE, ROTA_SALVAR = "/__estudos/fonte", "/__estudos/salvar"
EDICOES_ANTERIORES = RAIZ / "edicoes-anteriores"  # cópia de cada arquivo antes de uma edição
# Página "Escrever" (só com --servir e logado): os resumos próprios ficam como rascunhos .html
# em ENTRADA/ até o "processe a entrada" (ver a seção "Rascunhos").
ENTRADA = RAIZ / "ENTRADA"
ROTA_RASCUNHOS, ROTA_RASCUNHO = "/__estudos/rascunhos", "/__estudos/rascunho"
ROTA_RASCUNHO_NOVO, ROTA_RASCUNHO_DESCARTAR = "/__estudos/rascunho-novo", "/__estudos/rascunho-descartar"
# Verificação ortográfica do Escrever (sistema/ortografia.py, dicionário em sistema/dicionario/)
ROTA_ORTOGRAFIA, ROTA_ORTOGRAFIA_ADICIONAR = "/__estudos/ortografia", "/__estudos/ortografia-adicionar"
TITULO_MAPA = "mapa mental"
# Tamanho de uma página do resumo geral, em caracteres de texto (cerca de uma folha A4).
CARACTERES_POR_PAGINA = 3000

# Sigla (aba colorida) e cor de cada matéria. Uma matéria nova recebe sigla automática e a
# próxima cor livre; acrescente-a aqui para fixar sigla e cor.
MATERIAS = {
    "Direito Tributário": ("TRIB", "m1"),
    "Contabilidade Geral e Avançada": ("CONT", "m2"),
    "Direito Constitucional": ("CONST", "m3"),
    "Direito Administrativo": ("ADM", "m4"),
    "Língua Portuguesa": ("PORT", "m5"),
    "Tecnologia da Informação": ("TI", "m6"),
}
CORES_LIVRES = ["m7", "m8"]
PALAVRAS_POR_MINUTO = 180


# ----------------------------------------------------------------------------- utilidades

def sem_acentos(s: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFKD", s) if not unicodedata.combining(c))


def slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", sem_acentos(s).lower()).strip("-") or "secao"


def texto_de_html(h: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", h))).strip()


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def recuo(linha: str) -> int:
    return len(linha) - len(linha.lstrip(" "))


def resumo_hash(texto: str) -> str:
    return hashlib.sha1(texto.encode("utf-8")).hexdigest()[:10]


# ----------------------------------------------------------------------------- blocos

RE_CERCA = re.compile(r"^\s*(`{3,})\s*([\w-]*)\s*$")
RE_TITULO = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
RE_REGUA = re.compile(r"^\s{0,3}([-*_])(?:\s*\1){2,}\s*$")
RE_ITEM = re.compile(r"^(\s*)([-*+]|\d{1,9}[.)])(\s+)(.*)$")
RE_SEPARADOR = re.compile(r"^\s*\|?\s*:?-+:?\s*(?:\|\s*:?-+:?\s*)*\|?\s*$")
# Opções da tabela seguinte, uma por linha logo acima dela (fora de uma tabela, são ignoradas):
# "<!-- colunas: 30 20 50 -->" (larguras em %, gravadas pelo editor do site) e
# "<!-- filtros: Classificação, Natureza -->" (colunas com filtro no site).
RE_OPCAO_TABELA = re.compile(r"^\s*<!--\s*(colunas|filtros):\s*(.*?)\s*-->\s*$")


def inicia_bloco(linha: str) -> bool:
    s = linha.lstrip()
    return bool(
        RE_CERCA.match(linha) or RE_TITULO.match(s) or RE_REGUA.match(linha)
        or s.startswith(">") or s.startswith("|") or RE_ITEM.match(linha)
        or RE_OPCAO_TABELA.match(linha)
    )


def dividir_linha(linha: str) -> list[str]:
    """Divide uma linha de tabela em células, respeitando `código` e \\|."""
    s = linha.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|") and not s.endswith("\\|"):
        s = s[:-1]
    celulas, atual, em_codigo, k = [], [], False, 0
    while k < len(s):
        c = s[k]
        if c == "\\" and k + 1 < len(s) and s[k + 1] == "|":
            atual.append("|")
            k += 2
            continue
        if c == "`":
            em_codigo = not em_codigo
        if c == "|" and not em_codigo:
            celulas.append("".join(atual).strip())
            atual = []
        else:
            atual.append(c)
        k += 1
    celulas.append("".join(atual).strip())
    return celulas


def alinhamentos(separador: str, n: int) -> list[str | None]:
    saida = []
    for c in dividir_linha(separador):
        c = c.strip()
        if c.startswith(":") and c.endswith(":"):
            saida.append("center")
        elif c.endswith(":"):
            saida.append("right")
        else:
            saida.append(None)
    return (saida + [None] * n)[:n]


def eh_tabela(linhas: list[str], i: int) -> bool:
    return (i + 1 < len(linhas) and linhas[i].lstrip().startswith("|")
            and bool(RE_SEPARADOR.match(linhas[i + 1])) and "-" in linhas[i + 1])


def ler_blocos(linhas: list[str]) -> list[dict]:
    """Blocos do texto. Cada bloco guarda as linhas de onde veio ([l0, l1)): ao gravar uma
    edição feita pelo site, os blocos que não mudaram voltam ao arquivo exatamente como eram."""
    blocos, i, n = [], 0, len(linhas)
    while i < n:
        if not linhas[i].strip():
            i += 1
            continue
        opcoes, k = {}, i
        while k < n and RE_OPCAO_TABELA.match(linhas[k]):
            m = RE_OPCAO_TABELA.match(linhas[k])
            opcoes[m.group(1)] = m.group(2)
            k += 1
        if opcoes and not eh_tabela(linhas, k):
            i = k  # opções sem tabela logo abaixo: ignoradas
            continue
        bloco, j = um_bloco(linhas, k)
        if "colunas" in opcoes:
            try:
                bloco["larguras"] = [float(x) for x in opcoes["colunas"].split()]
            except ValueError:
                pass
        if opcoes.get("filtros"):
            bloco["filtros"] = [x.strip() for x in opcoes["filtros"].split(",") if x.strip()]
        fim = j
        while fim > i and not linhas[fim - 1].strip():
            fim -= 1
        bloco["l0"], bloco["l1"] = i, fim
        blocos.append(bloco)
        i = j
    return blocos


def um_bloco(linhas: list[str], i: int) -> tuple[dict, int]:
    """Lê o bloco que começa na linha i (não vazia); devolve (bloco, linha seguinte)."""
    n, linha = len(linhas), linhas[i]
    m = RE_CERCA.match(linha)
    if m:
        buf, i = [], i + 1
        while i < n and not RE_CERCA.match(linhas[i]):
            buf.append(linhas[i])
            i += 1
        return {"t": "codigo", "texto": "\n".join(buf), "lang": m.group(2)}, i + 1
    m = RE_TITULO.match(linha.lstrip())
    if m:
        return {"t": "h", "nivel": len(m.group(1)), "texto": m.group(2)}, i + 1
    if RE_REGUA.match(linha):
        return {"t": "regua"}, i + 1
    if linha.lstrip().startswith(">"):
        buf = []
        while i < n and linhas[i].lstrip().startswith(">"):
            s = linhas[i].lstrip()[1:]
            buf.append(s[1:] if s.startswith(" ") else s)
            i += 1
        return {"t": "citacao", "blocos": ler_blocos(buf)}, i
    if eh_tabela(linhas, i):
        cab = dividir_linha(linha)
        alin = alinhamentos(linhas[i + 1], len(cab))
        corpo, i = [], i + 2
        while i < n and linhas[i].lstrip().startswith("|"):
            corpo.append(dividir_linha(linhas[i]))
            i += 1
        return {"t": "tabela", "cab": cab, "alin": alin, "linhas": corpo}, i
    if RE_ITEM.match(linha):
        return ler_lista(linhas, i)
    buf, i = [linha.strip()], i + 1
    while i < n and linhas[i].strip() and not inicia_bloco(linhas[i]):
        buf.append(linhas[i].strip())
        i += 1
    return {"t": "p", "texto": " ".join(buf)}, i


def ler_lista(linhas: list[str], i: int) -> tuple[dict, int]:
    m = RE_ITEM.match(linhas[i])
    base = len(m.group(1))
    ordenada = m.group(2)[0].isdigit()
    inicio = int(m.group(2)[:-1]) if ordenada else None
    itens, n = [], len(linhas)

    def irma(linha: str) -> bool:
        mm = RE_ITEM.match(linha)
        return bool(mm) and len(mm.group(1)) == base and mm.group(2)[0].isdigit() == ordenada

    while i < n:
        if not linhas[i].strip():
            j = i
            while j < n and not linhas[j].strip():
                j += 1
            if j < n and irma(linhas[j]):
                i = j
            else:
                break
        if not irma(linhas[i]):
            break
        m = RE_ITEM.match(linhas[i])
        coluna = len(m.group(1)) + len(m.group(2)) + len(m.group(3))
        buf, i = [m.group(4)], i + 1
        while i < n:
            linha = linhas[i]
            if not linha.strip():
                j = i
                while j < n and not linhas[j].strip():
                    j += 1
                if j < n and recuo(linhas[j]) > base and not irma(linhas[j]):
                    buf.extend([""] * (j - i))
                    i = j
                    continue
                break
            r = recuo(linha)
            if r > base:
                buf.append(linha[min(r, coluna):])
                i += 1
                continue
            break
        itens.append(ler_blocos(buf))
    return {"t": "ol" if ordenada else "ul", "inicio": inicio, "itens": itens}, i


RE_H12 = re.compile(r"^(#{1,2})\s+(.*?)\s*#*\s*$")


def separar_mapa(texto: str) -> tuple[str, str | None]:
    """Tira do tema a seção '## Mapa mental' e a devolve à parte (texto, mapa)."""
    linhas = texto.splitlines()
    ini = None
    for i, linha in enumerate(linhas):
        m = RE_H12.match(linha)
        if m and len(m.group(1)) == 2 and sem_acentos(m.group(2)).strip().lower() == TITULO_MAPA:
            ini = i
            break
    if ini is None:
        return texto, None
    fim = next((j for j in range(ini + 1, len(linhas)) if RE_H12.match(linhas[j])), len(linhas))
    resto = linhas[:ini] + linhas[fim:]
    while resto and not resto[-1].strip():
        resto.pop()
    return "\n".join(resto) + "\n", "\n".join(linhas[ini + 1:fim])


# ----------------------------------------------------------------------------- inline

RE_CODIGO = re.compile(r"(`+)(.+?)\1")
RE_VEREDITO = re.compile(r"\*\*(CERTO|ERRADO)\*\*")
RE_NEGRITO_ITALICO = re.compile(r"\*\*\*(?=\S)(.+?)(?<=\S)\*\*\*")
RE_NEGRITO = re.compile(r"\*\*(?=\S)(.+?)(?<=\S)\*\*")
RE_ITALICO = re.compile(r"(?<![*\w])\*(?=[^\s*])(.+?)(?<=[^\s*])\*(?![*\w])")
RE_A_ESTUDAR = re.compile(r"\(a estudar\)|(?<=— )a estudar\b")
RE_PEGADINHA = re.compile(r"^(?P<s>.*?)\s*→\s*\*\*(?P<v>CERTO|ERRADO)\*\*(?P<x>.*)$")
RE_NOME_BANCA = re.compile(r"\s*[-–—(]?\s*\bCEBRASPE\b\)?", re.I)
RE_ROTULO_PEGADINHA = re.compile(r"^(?:⚠️?\s*)?Pegadinha:\s*", re.I)
RE_VAZOU = re.compile(r"\*\*|`|\|\s*-{3,}|\]\(|^#{1,6}\s")
# Imagem ao lado do arquivo; a largura (em % da coluna de texto) vem do editor do site.
RE_IMAGEM_MD = re.compile(r"!\[([^\]]*)\]\(([^)\n]+)\)(?:\{largura=(\d{1,3})%\})?")
RE_ESCAPE = re.compile(r"\\([\\`*_{}\[\]()#+\-.!|<>])")
# Marcas HTML aceitas no texto: <br> (quebra de linha), <u> (sublinhado) e <b>/<i>, que o editor
# usa quando o negrito ou o itálico começa ou termina no meio de uma palavra.
RE_TAG_MD = re.compile(r"<(/?)(br|u|b|i)>")
TIPOS_IMAGEM = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png",
                ".gif": "image/gif", ".webp": "image/webp"}
SELO_A_ESTUDAR = '<span class="est">a estudar</span>'


def envolto_em_parenteses(s: str) -> bool:
    if not (s.startswith("(") and s.endswith(")")):
        return False
    nivel = 0
    for k, c in enumerate(s):
        nivel += c == "("
        nivel -= c == ")"
        if nivel == 0 and k < len(s) - 1:
            return False
    return nivel == 0


def separar_veredito(md: str) -> tuple[str, str, str]:
    """'"Afirmação" → **ERRADO** (explicação)' vira ('E', '"Afirmação"', 'explicação')."""
    m = RE_PEGADINHA.match(md)
    if not m:
        return "", md, ""
    enunciado = m.group("s").strip()
    if len(enunciado) > 1 and enunciado.startswith('"') and enunciado.endswith('"') \
            and enunciado.count('"') == 2:
        enunciado = "“" + enunciado[1:-1] + "”"
    explicacao = m.group("x").strip()
    if explicacao.endswith("."):
        explicacao = explicacao[:-1].rstrip()
    if envolto_em_parenteses(explicacao):
        explicacao = explicacao[1:-1].strip()
    return m.group("v")[0], enunciado, explicacao


def classificar_citacao(texto: str, anterior: dict | None) -> str:
    t = texto.lstrip()
    if RE_ROTULO_PEGADINHA.match(t) or re.match(r"^(⚠️?\s*)?Pegadinha\b", t, re.I):
        return "peg"
    if t.startswith("⚠"):
        return "alerta"
    if t.startswith("\U0001f517"):
        return "ligacao"
    if t.startswith("Divergência"):
        return "div"
    if t[:1] in "\"“":
        return "lei"
    if re.match(r"^(Legenda|Versão)", t):
        return "meta"
    if anterior and anterior["t"] == "h" and re.search(r"\bart\.", anterior["texto"]):
        return "lei"
    return "info"


# ----------------------------------------------------------------------------- renderização

def num_curto(x: float) -> str:
    return f"{x:.1f}".rstrip("0").rstrip(".")


def colunas_html(b: dict, ncol: int) -> tuple[str, str]:
    """(classe, <colgroup>) de uma tabela com larguras escolhidas no editor; senão ("", "")."""
    larguras = b.get("larguras") or []
    if len(larguras) != ncol or not all(x > 0 for x in larguras):
        return "", ""
    total = sum(larguras)
    cols = "".join(f'<col style="width:{num_curto(x * 100 / total)}%">' for x in larguras)
    return ' class="com-larguras"', f"<colgroup>{cols}</colgroup>"


class Renderizador:
    """Converte os blocos de um documento em HTML, índice de busca e pegadinhas.

    Os arquivos do resumo sintético são do estudante e entram como estão: não geram avisos,
    ligações "Citado em" nem itens na página de pegadinhas.
    """

    def __init__(self, base: "Base", doc: dict):
        self.base = base
        self.doc = doc
        self.bruto = doc.get("tipo") == "sint"
        self.n = 0
        self.toc: list[dict] = []
        self.titulos: list[dict] = []  # todos os títulos (## a ######), para as questões turbo
        self.ids: set[str] = set()
        self.indice: list[list] = []
        self.pegadinhas: list[dict] = []
        self.ns_titulo: set[int] = set()
        self.ns_peg: set[int] = set()
        self.h2 = self.h3 = None
        self.peg_h2 = self.peg_h3 = False
        self.titulo: str | None = None
        self.palavras = 0

    def aviso(self, msg: str) -> None:
        if not self.bruto:
            self.base.aviso(self.doc, msg)

    # -- inline
    def inline(self, md: str, registrar: bool = True, editor: bool = False) -> str:
        """Uma linha de Markdown em HTML. Com editor=True, sai o HTML simples que o editor do
        site edita (sem links entre temas, selos nem veredito colorido): ver `montar_md`."""
        guardados: list[str] = []

        def guardar(h: str) -> str:
            guardados.append(h)
            return f"\x00{len(guardados) - 1}\x00"

        def marca(m: re.Match) -> str:
            fecha, tag = m.group(1), m.group(2)
            if tag == "br":
                return m.group(0) if fecha else guardar("<br>")
            return guardar(m.group(0)) if tag in pares else m.group(0)

        # "\*" literal, imagens e as marcas <br>, <u>, <b> e <i> (as três últimas só em pares).
        md = RE_ESCAPE.sub(lambda m: guardar(html.escape(m.group(1), quote=False)), md)
        md = RE_IMAGEM_MD.sub(
            lambda m: guardar(self.imagem(m.group(1), m.group(2), m.group(3), editor)), md)
        pares = {t for t in ("u", "b", "i") if md.count(f"<{t}>") == md.count(f"</{t}>")}
        md = RE_TAG_MD.sub(marca, md)
        s = RE_CODIGO.sub(lambda m: guardar(self.codigo(m.group(2), registrar, editor)), md)
        s = html.escape(s, quote=False)
        if not editor:
            s = RE_VEREDITO.sub(
                lambda m: guardar(f'<span class="vd vd-{m.group(1)[0]}">{m.group(1)}</span>'), s)
        s = RE_NEGRITO_ITALICO.sub(r"<strong><em>\1</em></strong>", s)
        s = RE_NEGRITO.sub(r"<strong>\1</strong>", s)
        s = RE_ITALICO.sub(r"<em>\1</em>", s)
        if not editor:
            s = RE_A_ESTUDAR.sub(SELO_A_ESTUDAR, s)
        while "\x00" in s:  # um trecho guardado pode conter outro (ex.: "\*" dentro de `código`)
            s = re.sub(r"\x00(\d+)\x00", lambda m: guardados[int(m.group(1))], s)
        return s

    def imagem(self, alt: str, arquivo: str, largura: str | None = None,
               editor: bool = False) -> str:
        """Imagem guardada ao lado do arquivo, embutida na página (o site é um arquivo só)."""
        pasta = self.doc.get("pasta_abs")
        caminho = (pasta / arquivo).resolve() if pasta else None
        tipo = TIPOS_IMAGEM.get(caminho.suffix.lower()) if caminho else None
        extra = f' style="width:{min(100, int(largura))}%"' if largura and int(largura) else ""
        if editor:
            extra += f' data-arquivo="{esc(arquivo)}"'
        if not tipo or caminho.parent != pasta.resolve() or not caminho.is_file():
            self.base.aviso(self.doc, f"imagem não encontrada: {arquivo}")
            if editor:
                return f'<img alt="{esc(alt or "imagem não encontrada")}"{extra}>'
            return f"[imagem não encontrada: {html.escape(arquivo, quote=False)}]"
        dados = base64.b64encode(caminho.read_bytes()).decode("ascii")
        return f'<img src="data:{tipo};base64,{dados}" alt="{esc(alt)}"{extra}>'

    def codigo(self, conteudo: str, registrar: bool, editor: bool = False) -> str:
        c = conteudo.strip()
        if editor:
            return f"<code>{html.escape(c, quote=False)}</code>"
        registrar = registrar and not self.bruto
        ref, _, sec = c.partition("#")
        if ref.endswith(".md") and sec.strip():  # `tema.md#Título da seção`: link para a seção
            alvo = self.base.resolver(ref.strip(), self.doc)
            if alvo:
                destino, _ = alvo
                if registrar:
                    self.base.ligar(self.doc, destino)
                return self.base.link(destino, sec.strip(), self.doc, slug(sec))
            if registrar:
                self.aviso(f"referência não encontrada: `{c}`")
            return f"<code>{html.escape(c, quote=False)}</code>"
        if c.endswith(".md") or c.endswith("/"):
            alvo = self.base.resolver(c, self.doc)
            if alvo:
                destino, rotulo = alvo
                if registrar:
                    self.base.ligar(self.doc, destino)
                return self.base.link(destino, rotulo, self.doc)
            if c.endswith(".md") and registrar:
                self.aviso(f"referência não encontrada: `{c}`")
        return f"<code>{html.escape(c, quote=False)}</code>"

    # -- índice
    def secao(self) -> str:
        return " › ".join(x for x in (self.h2, self.h3) if x)

    def indexar(self, n: int, texto: str) -> None:
        if texto:
            self.indice.append([self.doc["id"], n, self.secao(), texto])
            self.palavras += len(texto.split())

    def novo(self) -> int:
        self.n += 1
        return self.n

    # -- blocos
    def blocos(self, blocos: list[dict], prof: int = 0, lista: bool = False):
        """HTML dos blocos; com lista=True, uma parte por bloco de primeiro nível."""
        partes, anterior = [], None
        for b in blocos:
            t = b["t"]
            if t == "h":
                partes.append(self.titulo_html(b))
            elif t == "p":
                partes.append(self.paragrafo(b["texto"]))
            elif t in ("ul", "ol"):
                partes.append(self.lista(b, prof))
            elif t == "tabela":
                partes.append(self.tabela(b))
            elif t == "citacao":
                partes.append(self.citacao(b, prof, anterior))
            elif t == "codigo":
                partes.append(self.codigo_bloco(b))
            elif t == "regua":
                partes.append("<hr>")
            anterior = b
        partes = [p for p in partes if p]
        return partes if lista else "\n".join(partes)

    def titulo_html(self, b: dict) -> str:
        md = b["texto"]
        if not self.bruto and re.search(r"pegadinha", md, re.I):
            md = RE_NOME_BANCA.sub("", md)  # o site não mostra o nome da banca (30/09/2026)
        conteudo = self.inline(md)
        texto = texto_de_html(conteudo)
        if b["nivel"] == 1 and self.titulo is None and not self.bruto:
            self.titulo = texto
            return ""
        nivel = max(2, b["nivel"])
        raiz = slug(texto)
        hid, k = raiz, 2
        while hid in self.ids:
            hid, k = f"{raiz}-{k}", k + 1
        self.ids.add(hid)
        self.titulos.append({"id": hid, "t": texto})
        eh_peg = bool(re.search(r"pegadinha", texto, re.I))
        if nivel == 2:
            self.h2, self.h3, self.peg_h2, self.peg_h3 = texto, None, eh_peg, False
        elif nivel == 3:
            self.h3, self.peg_h3 = texto, eh_peg
        if nivel <= 3:
            self.toc.append({"id": hid, "n": nivel, "t": texto})
        n = self.novo()
        self.ns_titulo.add(n)
        self.indexar(n, texto)
        return f'<h{nivel} id="{hid}" data-b="{n}">{conteudo}</h{nivel}>'

    def paragrafo(self, md: str) -> str:
        conteudo = self.inline(md)
        n = self.novo()
        self.indexar(n, texto_de_html(conteudo))
        return f'<p data-b="{n}">{conteudo}</p>'

    def lista(self, b: dict, prof: int) -> str:
        tag = b["t"]
        inicio = f' start="{b["inicio"]}"' if tag == "ol" and b["inicio"] not in (None, 1) else ""
        pegadinhas = prof == 0 and (self.peg_h2 or self.peg_h3)
        if pegadinhas:
            itens = "".join(self.item_pegadinha(item) for item in b["itens"])
            return f'<{tag}{inicio} class="peg-lista">{itens}</{tag}>'
        itens = "".join(f"<li>{self.blocos(item, prof + 1)}</li>" for item in b["itens"])
        return f"<{tag}{inicio}>{itens}</{tag}>"

    def corpo_pegadinha(self, md: str, registrar: bool) -> tuple[str, str]:
        v, enunciado, explicacao = separar_veredito(md)
        corpo = f'<span class="peg-s">{self.inline(enunciado, registrar)}</span>'
        if v and explicacao:
            corpo += f' <span class="peg-x">{self.inline(explicacao, registrar)}</span>'
        return v, corpo

    @staticmethod
    def li_pegadinha(v: str, n: int, conteudo: str) -> str:
        rotulo = {"C": "Certo", "E": "Errado"}.get(v, "Observação")
        return (f'<li class="peg peg-{v or "n"}" data-b="{n}">'
                f'<span class="peg-v" role="img" aria-label="{rotulo}"></span>'
                f'<div class="peg-c">{conteudo}</div></li>')

    def item_pegadinha(self, item: list[dict]) -> str:
        n = self.novo()
        self.ns_peg.add(n)
        if item and item[0]["t"] == "p":
            v, corpo = self.corpo_pegadinha(item[0]["texto"], True)
            resto = item[1:]
        else:
            v, corpo, resto = "", "", item
        self.indexar(n, texto_de_html(corpo))
        if resto:
            corpo += self.blocos(resto, 1)
        li = self.li_pegadinha(v, n, corpo)
        if not self.bruto:
            self.pegadinhas.append({"d": self.doc["id"], "b": n, "v": v, "h": li})
        return li

    def citacao(self, b: dict, prof: int, anterior: dict | None) -> str:
        primeiro = next((x["texto"] for x in b["blocos"] if x["t"] == "p"), "")
        tipo = classificar_citacao(texto_de_html(self.inline(primeiro, False)), anterior)
        n_inicio = self.n + 1
        interno = self.blocos(b["blocos"], prof + 1)
        if tipo == "peg" and prof == 0 and primeiro:
            self.ns_peg.add(n_inicio)
            v, corpo = self.corpo_pegadinha(RE_ROTULO_PEGADINHA.sub("", primeiro), False)
            if not self.bruto:
                self.pegadinhas.append({"d": self.doc["id"], "b": n_inicio, "v": v,
                                        "h": self.li_pegadinha(v, n_inicio, corpo)})
        return f'<blockquote class="nota nota-{tipo}">{interno}</blockquote>'

    def tabela(self, b: dict) -> str:
        ncol = len(b["cab"])

        def celula(tag: str, md: str, k: int) -> str:
            estilo = f' style="text-align:{b["alin"][k]}"' if b["alin"][k] else ""
            return f"<{tag}{estilo}>{self.inline(md)}</{tag}>"

        def linha_html(cels: list[str]) -> str:
            n = self.novo()
            self.indexar(n, " | ".join(t for t in map(texto_de_html, cels) if t))
            return f'<tr data-b="{n}">' + "".join(cels) + "</tr>"

        cab = linha_html([celula("th", c, k) for k, c in enumerate(b["cab"])])
        corpo = []
        for linha in b["linhas"]:
            if len(linha) != ncol:
                self.aviso(f"linha de tabela com {len(linha)} colunas (esperadas {ncol}): "
                           f"{linha[0][:50]}")
            linha = (linha + [""] * ncol)[:ncol]
            corpo.append(linha_html([celula("td", c, k) for k, c in enumerate(linha)]))
        classe, colunas = colunas_html(b, ncol)
        filtros = (f' data-filtros="{esc("|".join(b["filtros"]))}"'
                   if b.get("filtros") else "")  # o site monta os filtros (ver prepararFiltros)
        return (f'<div class="tabela"{filtros}><table{classe}>{colunas}<thead>{cab}</thead>'
                f'<tbody>{"".join(corpo)}</tbody></table></div>')

    def codigo_bloco(self, b: dict) -> str:
        n = self.novo()
        self.indexar(n, re.sub(r"\s+", " ", b["texto"]).strip())
        return (f'<div class="codigo"><pre data-b="{n}"><code>'
                f'{html.escape(b["texto"], quote=False)}</code></pre></div>')

    def texto_simples(self, texto: str) -> list[str]:
        """Arquivo .txt: um parágrafo por bloco separado por linha em branco, quebras mantidas."""
        partes = []
        for par in re.split(r"\n[ \t]*\n", texto.strip("\n")):
            if not par.strip():
                continue
            n = self.novo()
            self.indexar(n, re.sub(r"\s+", " ", par).strip())
            partes.append(f'<p class="txt" data-b="{n}">{html.escape(par.rstrip(), quote=False)}</p>')
        return partes


# ----------------------------------------------------------------------------- mapa mental

PALAVRAS_VAZIAS = set(
    "a o e as os um uma uns umas de da do das dos em no na nos nas ao aos por pelo pela pelos "
    "pelas para pra com sem sob sobre que se ou nem mas como mais menos ja nao sim ser so sua "
    "seu suas seus lhe isso esta este essa esse entre ate apos quando onde qual quais cada toda "
    "todo todas todos outro outra outros outras ha ex etc".split())


def tokens(texto: str) -> set[str]:
    saida = set()
    for t in re.findall(r"[a-z0-9]+", sem_acentos(texto).lower()):
        if len(t) < 2 or t in PALAVRAS_VAZIAS:
            continue
        if len(t) > 4 and t.endswith("s"):
            t = t[:-1]
        saida.add(t[:6])
    return saida


def ligar_mapa(nos: list[dict], r: Renderizador) -> None:
    """Liga cada nó do mapa ao trecho do tema que mais se parece com ele (campo "b")."""
    entradas = [(n, secao, tokens(texto)) for _, n, secao, texto in r.indice]
    if not entradas:
        return
    df: dict[str, int] = {}
    for _, _, ts in entradas:
        for t in ts:
            df[t] = df.get(t, 0) + 1
    idf = {t: math.log(1 + len(entradas) / c) for t, c in df.items()}
    fracas = re.compile(r"^(base legal|relac|pegadinha)")

    def melhor(proprios: set[str], contexto: set[str], ramo: bool) -> int | None:
        nota_max, escolhido = 0.0, None
        for n, secao, ts in entradas:
            nota = sum(idf[t] for t in proprios & ts)
            if not nota:
                continue
            nota += 0.3 * sum(idf[t] for t in (contexto - proprios) & ts)
            nota /= 1 + len(ts) / 30  # trecho curto e certeiro vence trecho longo e genérico
            if n in r.ns_titulo:
                nota *= 1.5 if ramo else 1.1
            if n in r.ns_peg:
                nota *= 0.6
            if fracas.match(sem_acentos(secao).lower()):
                nota *= 0.4
            if nota > nota_max:
                nota_max, escolhido = nota, n
        return escolhido if nota_max >= 0.8 else None

    def visitar(no: dict, contexto: set[str]) -> None:
        proprios = tokens(texto_de_html(no["t"]))
        b = melhor(proprios, contexto, bool(no.get("c")))
        if b:
            no["b"] = b
        for filho in no.get("c", []):
            visitar(filho, contexto | proprios)

    for no in nos:
        visitar(no, set())


# ----------------------------------------------------------------------------- base

def ler_assuntos(caminho: Path) -> tuple[list[str], dict]:
    """Lê a ordem pedagógica (matérias e arquivos), o resumo e o status de cada tema."""
    ordem, tabela, materia, k = [], {}, None, 0
    if not caminho.exists():
        return ordem, tabela
    for linha in caminho.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^##\s+(.+?)\s*$", linha)
        if m:
            materia = m.group(1).strip()
            ordem.append(materia)
            continue
        if materia and linha.lstrip().startswith("|"):
            cels = dividir_linha(linha)
            if len(cels) >= 4 and cels[1].startswith("`") and cels[1].endswith("`"):
                tabela[(materia, cels[0], cels[1].strip("`"))] = (k, cels[2], cels[3])
                k += 1
    return ordem, tabela


def chave_materia(nome: str) -> str:
    return re.sub(r"\s+", " ", sem_acentos(nome).lower()).strip()


def titulo_do_md(texto: str) -> str | None:
    for linha in texto.splitlines():
        m = re.match(r"^#\s+(.*?)\s*#*\s*$", linha)
        if m:
            return re.sub(r"[*`]", "", m.group(1)).strip()
    return None


def sigla_automatica(nome: str) -> str:
    vazias = {"direito", "de", "da", "do", "das", "dos", "e", "geral", "avançada"}
    palavras = [p for p in nome.split() if p.lower() not in vazias] or [nome]
    p = sem_acentos(palavras[0]).upper()
    return p if len(p) <= 6 else p[:4]


def chave_sintetico(p: Path) -> tuple:
    m = re.match(r"^\s*(\d+)", p.stem)
    return (0, int(m.group(1)), p.name.lower()) if m else (1, 0, p.name.lower())


# Título numerado no começo da linha, com até três níveis: "1. Taxas", "**1. Taxas**",
# "### 1.2. Base de cálculo", "1.1– Regime", "1.Atos", "1.1.3 Retificação". Não pega "1.1.1.1",
# "10.000", "1ª" nem "10%".
RE_NUM_TITULO = re.compile(
    r"^(?P<pre>#{1,6}[ \t]+(?:\*\*)?|\*\*)?(?P<a>\d{1,3})"
    r"(?:\.(?P<b>[1-9]\d?)(?:\.(?P<c>[1-9]\d?))?)?(?![\d.]*\d)(?![/,%ºª°])")
# Item de lista numerada do Word que é, na verdade, um título: o negrito é a linha inteira (ou vai
# até um <br>), como "3. **Conceito**<br>a) ...". Item de lista de verdade tem texto depois do
# negrito ("1. **Rótulo:** explicação") e não entra aqui. Até 3 espaços de recuo.
RE_ITEM_TITULO = re.compile(r"^ {0,3}(?P<a>\d{1,3})\.[ \t]+\*\*(?P<t>[^*\n]+)\*\*[ \t]*(?:<br>.*)?$")


def renumerar(texto: str, estado: dict, markdown: bool) -> str:
    """Refaz a numeração dos títulos em sequência única, na ordem em que aparecem.

    O resumo sintético é uma colagem de resumos soltos, e a numeração recomeça no meio
    ("1, 2, 3, 1..."). O nível principal segue em sequência na matéria inteira; o subnível
    (1.1, 1.2...) acompanha o título principal em que está e recomeça em cada um. O mesmo título
    com o mesmo número repetido logo em seguida é continuação (mantém o número; os subtítulos
    seguem). O terceiro nível (1.1.1) acompanha o subnível em que está. Só os números mudam; o
    resto da linha fica igual. `estado` guarda os contadores entre os arquivos da matéria. Em
    Markdown, "1. item" sem negrito é item de lista (fica como está); título é o que vem em
    negrito, em "#" ou escapado ("1\\."). Exceção (03/10/2026): item de lista numerada cujo
    negrito é a linha inteira (RE_ITEM_TITULO) é título e entra na sequência.
    """
    linhas = texto.split("\n")
    em_codigo = False
    for i, linha in enumerate(linhas):
        if RE_CERCA.match(linha):
            em_codigo = not em_codigo
            continue
        item = None if em_codigo or not markdown else RE_ITEM_TITULO.match(linha)
        if item:
            nome = (item.group("a"), nucleo_titulo(item.group("t")))
            if not (nome[1] and nome == estado.get("titulo")):
                estado["a"] = estado.get("a", 0) + 1
                estado["b"] = estado["c"] = 0
                estado["titulo"] = nome
            linhas[i] = linha[:item.start("a")] + str(estado["a"]) + linha[item.end("a"):]
            continue
        m = None if em_codigo else RE_NUM_TITULO.match(linha)
        if not m:
            continue
        resto = linha[m.end():]
        if m.group("b") is None:
            separador = re.match(r"(\\?\.|\))\s*\S|\s*[-–—]\s", resto)
            if not separador or (markdown and not m.group("pre") and not resto.startswith("\\")):
                continue
            nome = (m.group("a"), nucleo_titulo(resto))
            if nome[1] and nome == estado.get("titulo"):
                # O mesmo título, com o mesmo número, repetido logo em seguida (colagem feita em
                # duas vezes): é continuação dele; os subtítulos seguem de onde pararam.
                linhas[i] = linha[:m.start("a")] + str(estado["a"]) + resto
                continue
            estado["a"] = estado.get("a", 0) + 1
            estado["b"] = estado["c"] = 0
            estado["titulo"] = nome
            linhas[i] = linha[:m.start("a")] + str(estado["a"]) + resto
        else:
            if not re.match(r"\.?\s*[-–—]?\s*\S", resto):
                continue
            estado["a"] = max(estado.get("a", 0), 1)
            if m.group("c") is None:
                estado["b"] = estado.get("b", 0) + 1
                estado["c"] = 0
                numero = f"{estado['a']}.{estado['b']}"
            else:
                estado["b"] = max(estado.get("b", 0), 1)
                estado["c"] = estado.get("c", 0) + 1
                numero = f"{estado['a']}.{estado['b']}.{estado['c']}"
            linhas[i] = linha[:m.start("a")] + numero + resto
    return "\n".join(linhas)


def nucleo_titulo(resto: str) -> str:
    """Nome do título sem número, marcas e complementos, para reconhecer um título repetido."""
    texto = re.sub(r"^\\?[.)]?\s*[-–—]?\s*", "", resto)
    texto = re.split(r"<br>|\(", texto)[0]
    texto = re.sub(r"[*_\\#`]", "", texto)
    return re.sub(r"\s+", " ", sem_acentos(texto).lower()).strip(" .:-–—")


def pastas_das_materias() -> dict[str, Path]:
    return {slug(p.name): p for p in sorted(BASE.iterdir()) if p.is_dir() and p.name != CONTROLE}


def proxima_parte(pasta: Path) -> str:
    """Nome-base da próxima parte do resumo sintético: "NN - AAAA-MM-DD"."""
    numeros = [int(m.group(1)) for p in pasta.iterdir() if p.is_file()
               for m in [re.match(r"^\s*(\d+)", p.stem)] if m]
    return f"{max(numeros, default=0) + 1:02d} - {date.today().isoformat()}"


def salvar_sintetico(pasta_materia: Path, texto: str = "", docx: bytes = b"") -> Path:
    """Grava a próxima parte do resumo sintético, sem alterar o conteúdo.

    Texto colado vira .txt exatamente como veio. Um .docx vira .md com a mesma formatação
    (negrito, títulos, listas, tabelas), e as imagens dele ficam ao lado, como arquivos.
    """
    pasta = pasta_materia / PASTA_SINTETICO
    pasta.mkdir(exist_ok=True)
    nome = proxima_parte(pasta)
    if not docx:
        caminho = pasta / f"{nome}.txt"
        with open(caminho, "x", encoding="utf-8", newline="") as f:
            f.write(texto)
        return caminho
    blocos, midias = docx_para_blocos(docx)
    md = gravar_midias("\n\n".join(b for b, _ in blocos), midias, pasta, nome)
    caminho = pasta / f"{nome}.md"
    with open(caminho, "x", encoding="utf-8", newline="\n") as f:
        f.write(md + "\n")
    return caminho


def html_para_md(h: str, pasta: Path, nome: str) -> str:
    """Converte HTML (o resumo lido de uma página, como a do Guruja) em Markdown no estilo da base.

    Usa o mesmo conversor do editor do site (Escritor): negrito, itálico, sublinhado, títulos,
    listas, tabelas e quebras de linha. Imagens têm de vir embutidas (src="data:..."); viram
    arquivos ao lado ("<nome> - imagem N.ext"). Se alguma palavra ou imagem se perderia na
    conversão, nada fica gravado (ErroEdicao).
    """
    raiz = ler_html(h)
    caminho = pasta / f"{nome}.md"
    novas: list[tuple[Path, bytes]] = []
    for k, img in enumerate(elementos(raiz, "img"), 1):
        src = img.attrs.get("src", "").strip()
        m = re.match(r"data:image/(png|jpe?g|gif|webp);base64,(.+)$", src, re.S)
        if not m:
            raise ErroEdicao(f"imagem sem os dados embutidos (só o endereço): {src[:100]}")
        extensao = ".jpg" if m.group(1).startswith("jp") else "." + m.group(1)
        arquivo = f"{nome} - imagem {k}{extensao}"
        img.attrs["data-arquivo"] = arquivo
        img.attrs["alt"] = re.sub(r"\s+", " ", img.attrs.get("alt", "")).strip() or "imagem"
        novas.append((pasta / arquivo, base64.b64decode(m.group(2))))
    for destino, dados in novas:
        if destino.exists():
            raise ErroEdicao(f"já existe {destino.name}")
    for destino, dados in novas:
        destino.write_bytes(dados)
    try:
        md = "\n\n".join(Escritor(renderizador_editor(caminho)).blocos(raiz.filhos))
        if not md.strip():
            raise ErroEdicao("nenhum texto encontrado no HTML")
        md += "\n"
        enviado = palavras_e_imagens(raiz)
        gravado = palavras_e_imagens(ler_html(html_editor(md, caminho)))
        if enviado != gravado:
            for k, (x, y) in enumerate(zip(enviado[0] + [""], gravado[0] + [""])):
                if x != y:
                    perto = " ".join(enviado[0][max(0, k - 6):k + 6])
                    raise ErroEdicao(f"a conversão mudaria o texto perto de “{perto}”; nada foi gravado")
            raise ErroEdicao("a conversão perderia uma imagem; nada foi gravado")
    except Exception:
        for destino, _ in novas:
            destino.unlink(missing_ok=True)
        raise
    return md


def importar_html(materia: str, arquivo: Path, origem: str = "") -> Path:
    """--importar-html: salva o HTML como a próxima parte do resumo sintético da matéria.

    Com `origem` (ex.: "endereço da página | título"), registra a importação em
    _CONTROLE/guruja.md, que lista o que já veio do Guruja (para não importar duas vezes).
    """
    pastas = pastas_das_materias()
    pasta_materia = pastas.get(slug(materia))
    if pasta_materia is None:
        raise ErroEdicao(f"matéria desconhecida: {materia} (há: {', '.join(p.name for p in pastas.values())})")
    pasta = pasta_materia / PASTA_SINTETICO
    pasta.mkdir(exist_ok=True)
    nome = proxima_parte(pasta)
    md = html_para_md(decodificar(arquivo.read_bytes()), pasta, nome)
    caminho = pasta / f"{nome}.md"
    with open(caminho, "x", encoding="utf-8", newline="\n") as f:
        f.write(md)
    if origem.strip():
        registro = BASE / CONTROLE / "guruja.md"
        if not registro.exists():
            registro.write_text(
                "# Importações do Guruja\n\n"
                "Resumos sintéticos trazidos do Guruja (python sistema/gerar.py --importar-html). "
                "Um resumo listado aqui não é importado de novo.\n\n"
                "| Data | Disciplina | Parte criada | Origem no Guruja |\n|---|---|---|---|\n",
                encoding="utf-8", newline="\n")
        celula = origem.strip().replace("|", "/").replace("\n", " ")
        with open(registro, "a", encoding="utf-8", newline="\n") as f:
            f.write(f"| {date.today().isoformat()} | {pasta_materia.name} | {caminho.name} | {celula} |\n")
    return caminho


def gravar_midias(md: str, midias: dict, pasta: Path, nome: str) -> str:
    """Salva as imagens usadas no texto ao lado dele e troca as marcas pelos nomes dos arquivos."""
    usadas = [rid for rid in midias if f"](§{rid}§)" in md]
    for k, rid in enumerate(usadas, 1):
        extensao, dados = midias[rid]
        arquivo = f"{nome} - imagem {k}{extensao}"
        (pasta / arquivo).write_bytes(dados)
        md = md.replace(f"](§{rid}§)", f"]({arquivo})")
    return md


# ----------------------------------------------------------------------------- .docx → Markdown

W_NS = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
R_NS = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
A_NS = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
EXTENSOES_IMAGEM = {".jpg", ".jpeg", ".png", ".gif", ".webp"}


def _md_escapar(texto: str) -> str:
    return texto.replace("\\", "\\\\").replace("*", "\\*").replace("`", "\\`").replace("|", "\\|")


def _md_trechos(trechos: list) -> str:
    """Junta trechos (texto, negrito, itálico) em Markdown, com as marcas fora dos espaços."""
    unidos: list = []
    for texto, negrito, italico in trechos:
        if unidos and unidos[-1][1:] == (negrito, italico):
            unidos[-1] = (unidos[-1][0] + texto, negrito, italico)
        else:
            unidos.append((texto, negrito, italico))
    saida = []
    for texto, negrito, italico in unidos:
        for k, pedaco in enumerate(texto.split("\n")):
            if k:
                saida.append("<br>")
            miolo = pedaco.strip()
            if not miolo or not (negrito or italico):
                saida.append(_md_escapar(pedaco))
                continue
            marca = ("**" if negrito else "") + ("*" if italico else "")
            ini = pedaco[:len(pedaco) - len(pedaco.lstrip())]
            fim = pedaco[len(pedaco.rstrip()):]
            saida.append(f"{ini}{marca}{_md_escapar(miolo)}{marca[::-1]}{fim}")
    return "".join(saida)


def docx_para_blocos(dados: bytes) -> tuple[list, dict]:
    """Converte um .docx em blocos Markdown [(markdown, texto puro)] e imagens {id: (ext, bytes)}.

    Só usa a biblioteca padrão. Mantém negrito, itálico, títulos, listas (com a numeração que o
    Word mostra), tabelas, quebras de linha e imagens; cores e fontes não são levadas.
    """
    import xml.etree.ElementTree as ET
    import zipfile
    from io import BytesIO

    W = W_NS
    pacote = zipfile.ZipFile(BytesIO(dados))
    nomes = set(pacote.namelist())
    documento = ET.fromstring(pacote.read("word/document.xml"))
    estilos = {}
    if "word/styles.xml" in nomes:
        for s in ET.fromstring(pacote.read("word/styles.xml")).iter(W + "style"):
            n = s.find(W + "name")
            estilos[s.get(W + "styleId")] = n.get(W + "val") if n is not None else ""
    niveis_de, abstrato_de = {}, {}
    if "word/numbering.xml" in nomes:
        numeracao = ET.fromstring(pacote.read("word/numbering.xml"))
        for a in numeracao.iter(W + "abstractNum"):
            niveis = {}
            for lvl in a.iter(W + "lvl"):
                ini, fmt = lvl.find(W + "start"), lvl.find(W + "numFmt")
                niveis[int(lvl.get(W + "ilvl"))] = (
                    int(ini.get(W + "val")) if ini is not None else 1,
                    fmt.get(W + "val") if fmt is not None else "bullet")
            niveis_de[a.get(W + "abstractNumId")] = niveis
        for n in numeracao.iter(W + "num"):
            abstrato_de[n.get(W + "numId")] = n.find(W + "abstractNumId").get(W + "val")
    relacoes = {}
    if "word/_rels/document.xml.rels" in nomes:
        for r in ET.fromstring(pacote.read("word/_rels/document.xml.rels")):
            relacoes[r.get("Id")] = r.get("Target")
    midias, contadores = {}, {}

    def trechos_do(elemento) -> list:
        trechos = []
        for r in elemento.iter(W + "r"):
            rpr = r.find(W + "rPr")

            def ligado(tag: str) -> bool:
                e = rpr.find(W + tag) if rpr is not None else None
                return e is not None and e.get(W + "val") not in ("0", "false")

            negrito, italico = ligado("b"), ligado("i")
            for filho in r:
                if filho.tag == W + "t":
                    trechos.append((filho.text or "", negrito, italico))
                elif filho.tag == W + "tab":
                    trechos.append(("\t", negrito, italico))
                elif filho.tag in (W + "br", W + "cr"):
                    trechos.append(("\n", False, False))
            for blip in r.iter(A_NS + "blip"):
                rid = blip.get(R_NS + "embed")
                alvo = relacoes.get(rid, "")
                if alvo and "word/" + alvo in nomes:
                    midias[rid] = (Path(alvo).suffix.lower() or ".png", pacote.read("word/" + alvo))
                    trechos.append((f"\x02{rid}\x02", False, False))
        return trechos

    def em_markdown(trechos: list) -> str:
        md = _md_trechos(trechos)
        md = re.sub(r"\x02([^\x02]+)\x02", lambda m: f"![imagem](§{m.group(1)}§)", md)
        while md.endswith("<br>"):
            md = md[:-4].rstrip()
        return md

    def rotulo_lista(num_id: str, nivel: int) -> str:
        niveis = niveis_de.get(abstrato_de.get(num_id, ""), {})
        inicio, formato = niveis.get(nivel, (1, "bullet"))
        c = contadores.setdefault(num_id, {})
        c[nivel] = c.get(nivel, inicio - 1) + 1
        for k in [k for k in c if k > nivel]:
            del c[k]
        v = c[nivel]
        if formato == "decimal":
            return f"{v}."
        if formato in ("lowerLetter", "upperLetter"):
            letra = chr(96 + v) if formato == "lowerLetter" else chr(64 + v)
            return f"- {letra})"
        return "-"

    blocos = []
    for el in documento.find(W + "body"):
        if el.tag == W + "p":
            ppr = el.find(W + "pPr")
            estilo, lista = "", None
            if ppr is not None:
                ps = ppr.find(W + "pStyle")
                if ps is not None:
                    estilo = estilos.get(ps.get(W + "val"), ps.get(W + "val") or "").lower()
                npr = ppr.find(W + "numPr")
                if npr is not None and npr.find(W + "numId") is not None:
                    num_id = npr.find(W + "numId").get(W + "val")
                    ilvl = npr.find(W + "ilvl")
                    if num_id != "0":
                        lista = (num_id, int(ilvl.get(W + "val")) if ilvl is not None else 0)
            trechos = trechos_do(el)
            puro = "".join(t for t, _, _ in trechos).replace("\n", " ").strip()
            titulo = re.match(r"(?:heading|título|titulo)\s*(\d)", estilo)
            if titulo and puro:
                nivel = min(6, max(2, int(titulo.group(1))))
                blocos.append(("#" * nivel + " " + em_markdown([(t, False, i) for t, _, i in trechos]),
                               puro))
            elif lista and puro:
                recuo = "    " * lista[1]
                blocos.append((f"{recuo}{rotulo_lista(*lista)} {em_markdown(trechos)}", puro))
            elif puro or "\x02" in "".join(t for t, _, _ in trechos):
                md = em_markdown(trechos)
                if re.match(r"(\d{1,9}[.)]|[-+>#]|\|)\s", md):  # não virar lista ou título por acaso
                    md = re.sub(r"^(\d{1,9})([.)])", r"\1\\\2", md) if md[0].isdigit() else "\\" + md
                blocos.append((md, puro))
            else:
                blocos.append(("", ""))
        elif el.tag == W + "tbl":
            linhas = []
            for tr in el.findall(W + "tr"):
                celulas = []
                for tc in tr.findall(W + "tc"):
                    partes = [em_markdown(trechos_do(p)) for p in tc.findall(W + "p")]
                    celulas.append("<br>".join(x for x in partes if x.strip()).replace("\n", " "))
                linhas.append(celulas)
            puro = " ".join(re.sub(r"<br>|\\", " ", c) for ln in linhas for c in ln)
            if len(linhas) == 1 and len(linhas[0]) == 1:  # tabela de uma célula é um quadro de destaque
                blocos.append(("> " + linhas[0][0].replace("<br>", "\n> "), puro))
            elif linhas:
                n = max(len(ln) for ln in linhas)
                md = ["| " + " | ".join((ln + [""] * n)[:n]) + " |" for ln in linhas]
                md.insert(1, "|" + "---|" * n)
                blocos.append(("\n".join(md), puro))
    # Uma linha em branco entre blocos, nenhuma entre itens seguidos da mesma lista.
    juntos, anterior_lista = [], False
    for md, puro in blocos:
        if not md.strip():
            anterior_lista = False
            if juntos and juntos[-1][0] != "":
                juntos.append(("", ""))
            continue
        eh_lista = bool(re.match(r"\s*(-|\d+\.)\s", md)) and not md.startswith("\\")
        if juntos and juntos[-1][0] != "" and not (eh_lista and anterior_lista):
            juntos.append(("", ""))
        juntos.append((md, puro))
        anterior_lista = eh_lista
    while juntos and juntos[-1][0] == "":
        juntos.pop()
    saida, atual = [], []
    for md, puro in juntos:  # itens de lista seguidos ficam num bloco só
        if md == "":
            if atual:
                saida.append(("\n".join(m for m, _ in atual), " ".join(p for _, p in atual)))
                atual = []
        else:
            atual.append((md, puro))
    if atual:
        saida.append(("\n".join(m for m, _ in atual), " ".join(p for _, p in atual)))
    return saida, midias


def peso_parte(parte: str) -> int:
    """Espaço aproximado que um bloco ocupa na página, em caracteres de texto."""
    peso = len(texto_de_html(parte)) + 60
    peso += 45 * parte.count("<tr") + 25 * parte.count("<li")
    if re.match(r"<h[2-6]", parte):
        peso += 120
    if parte.startswith('<div class="codigo"'):
        peso += 30 * parte.count("\n")
    return peso


# ----------------------------------------------------------------------------- questões turbo
# Arquivo "ESTUDOS/<Matéria>/Questões Turbo/<tema>.md" (mesmo nome do arquivo do tema):
#
#   # Questões turbo — Taxas
#   <!-- cobertura
#   Conceito = 3f9a1c20b4
#   -->
#
#   ## Q001 · médio · Espécies de taxa
#   Enunciado (um ou mais parágrafos).
#   - Gabarito: CERTO
#   - Comentário: explicação (pode continuar nas linhas seguintes).
#
# O número identifica a questão no site (é nele que ficam as respostas do leitor): não renumere;
# questão apagada deixa o número vago. A seção é o título (## ou ###) do tema que a questão cobra:
# vira o link "Ver no resumo". A "cobertura" é escrita por --cobrir, nunca à mão.

DIFICULDADES = {"fácil": "f", "médio": "m", "difícil": "d"}
RE_QUESTAO = re.compile(r"^##\s+Q(\d{1,4})\s*·\s*([^·]+?)\s*·\s*(.+?)\s*$")
RE_GABARITO = re.compile(r"^-\s*Gabarito:\s*(\S+)\s*$", re.I)
RE_COMENTARIO = re.compile(r"^-\s*Comentário:\s*(.*)$", re.I)
RE_COBERTURA = re.compile(r"<!--\s*cobertura\s*\n(.*?)-->\n?", re.S)
INICIO_TEMA = "(início)"


def chave_secao(titulo: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", sem_acentos(re.sub(r"[*_`]", "", titulo)).lower()).strip()


def eh_relacoes(titulo: str) -> bool:
    return chave_secao(titulo).startswith("relac")


def secoes_do_tema(md: str) -> list[dict]:
    """Seções "## " do tema (texto já sem o mapa mental): título, texto, subtítulos e hash.
    O que vem antes da primeira seção (além do título) entra como "(início)"."""
    secoes = [{"t": INICIO_TEMA, "linhas": [], "subs": []}]
    cerca = False
    for linha in md.split("\n"):
        if RE_CERCA.match(linha):
            cerca = not cerca
        m = None if cerca else RE_TITULO.match(linha)
        if m and len(m.group(1)) == 2:
            secoes.append({"t": re.sub(r"[*_`]", "", m.group(2)).strip(), "linhas": [linha],
                           "subs": []})
            continue
        if m and len(m.group(1)) == 1 and secoes[-1]["t"] == INICIO_TEMA:
            continue  # o título do tema
        if m and len(m.group(1)) == 3:
            secoes[-1]["subs"].append(re.sub(r"[*_`]", "", m.group(2)).strip())
        secoes[-1]["linhas"].append(linha)
    saida = []
    for s in secoes:
        texto = "\n".join(s["linhas"]).strip()
        if texto and not eh_relacoes(s["t"]):
            saida.append({"t": s["t"], "texto": texto, "subs": s["subs"],
                          "hash": resumo_hash(texto)})
    return saida


def ler_questoes(texto: str) -> tuple[dict, list[dict], list[str]]:
    """(cobertura, questões, erros de formato) de um arquivo de questões."""
    cobertura = {}
    m = RE_COBERTURA.search(texto)
    if m:
        for linha in m.group(1).splitlines():
            if " = " in linha:
                nome, h = linha.rsplit(" = ", 1)
                cobertura[nome.strip()] = h.strip()
    questoes, erros, atual = [], [], None

    def fechar(q):
        if q is None:
            return
        rot = f"Q{q['n']:03d}"
        q["enun"] = "\n".join(q["enun"]).strip()
        q["com"] = "\n".join(q["com"]).strip()
        if q["dif"] not in DIFICULDADES:
            erros.append(f"{rot}: dificuldade '{q['dif']}' (use fácil, médio ou difícil)")
            q["dif"] = "médio"
        if q["gab"] is None:
            erros.append(f"{rot}: falta a linha '- Gabarito: CERTO' ou '- Gabarito: ERRADO'")
            return
        if not q["enun"]:
            erros.append(f"{rot}: enunciado vazio")
            return
        if not q["com"]:
            erros.append(f"{rot}: falta o comentário")
        if any(x["n"] == q["n"] for x in questoes):
            erros.append(f"{rot}: número repetido (a segunda foi ignorada)")
            return
        questoes.append(q)

    for linha in RE_COBERTURA.sub("", texto).replace("\r\n", "\n").split("\n"):
        mq = RE_QUESTAO.match(linha)
        if mq:
            fechar(atual)
            atual = {"n": int(mq.group(1)), "dif": mq.group(2).strip().lower(),
                     "sec": mq.group(3).strip(), "enun": [], "gab": None, "com": [], "fase": "e"}
            continue
        if linha.startswith("## "):
            erros.append(f"título fora do formato '## Q001 · médio · Seção': {linha[:60]}")
            fechar(atual)
            atual = None
            continue
        if atual is None:
            continue
        s = linha.strip()
        mg = RE_GABARITO.match(s)
        if mg and atual["fase"] == "e":
            g = sem_acentos(mg.group(1)).upper()
            if g in ("CERTO", "C"):
                atual["gab"] = "C"
            elif g in ("ERRADO", "E"):
                atual["gab"] = "E"
            else:
                erros.append(f"Q{atual['n']:03d}: gabarito '{mg.group(1)}' (use CERTO ou ERRADO)")
            atual["fase"] = "g"
            continue
        mc = RE_COMENTARIO.match(s)
        if mc and atual["fase"] == "g":
            atual["com"].append(mc.group(1))
            atual["fase"] = "c"
            continue
        if atual["fase"] == "e":
            atual["enun"].append(linha)
        elif atual["fase"] == "c":
            atual["com"].append(linha)
        elif s:
            erros.append(f"Q{atual['n']:03d}: texto solto entre o gabarito e o comentário")
    fechar(atual)
    return cobertura, questoes, erros


# ----------------------------------------------------------------------------- questões de múltipla escolha
# Arquivo "ESTUDOS/<Matéria>/Questões Múltipla Escolha/<tema>.md" (mesmo nome do arquivo do tema):
#
#   # Questões de múltipla escolha — Taxas
#   <!-- cobertura ... -->          (escrita por --cobrir, nunca à mão)
#
#   ## M001 · médio · FGV · Espécies de taxa
#   Enunciado (um ou mais parágrafos; afirmativas I, II, III em parágrafos próprios).
#   - A) alternativa
#   - B) alternativa
#   - C) alternativa
#   - D) alternativa
#   - E) alternativa
#   - Gabarito: C
#   - Comentário: por que a alternativa certa está certa e as principais erradas, erradas.
#
# O número (M001...) é a identidade da questão no site: não renumere. A banca é o ESTILO da
# questão (CEBRASPE ou FGV). Quatro alternativas (A-D) ou cinco (A-E).

BANCAS_ME = {"cebraspe": "C", "fgv": "F"}
RE_QUESTAO_ME = re.compile(r"^##\s+M(\d{1,4})\s*·\s*([^·]+?)\s*·\s*([^·]+?)\s*·\s*(.+?)\s*$")
RE_OPCAO_ME = re.compile(r"^-\s*([A-E])\)\s*(.*?)\s*$")
RE_GABARITO_ME = re.compile(r"^-\s*Gabarito:\s*([A-E])\b\s*\.?\s*$", re.I)


def ler_questoes_me(texto: str) -> tuple[dict, list[dict], list[str]]:
    """(cobertura, questões, erros de formato) de um arquivo de questões de múltipla escolha."""
    cobertura = {}
    m = RE_COBERTURA.search(texto)
    if m:
        for linha in m.group(1).splitlines():
            if " = " in linha:
                nome, h = linha.rsplit(" = ", 1)
                cobertura[nome.strip()] = h.strip()
    questoes, erros, atual = [], [], None

    def fechar(q):
        if q is None:
            return
        rot = f"M{q['n']:03d}"
        q["enun"] = "\n".join(q["enun"]).strip()
        q["com"] = "\n".join(q["com"]).strip()
        if q["dif"] not in DIFICULDADES:
            erros.append(f"{rot}: dificuldade '{q['dif']}' (use fácil, médio ou difícil)")
            q["dif"] = "médio"
        letras = [x[0] for x in q["ops"]]
        if letras not in (list("ABCD"), list("ABCDE")):
            erros.append(f"{rot}: alternativas {''.join(letras) or 'ausentes'} (use A-D ou A-E, em ordem)")
            return
        # sem .lower(): em Língua Portuguesa há alternativas que só diferem nas maiúsculas (de propósito)
        if len({" ".join(x[1].split()) for x in q["ops"]}) < len(q["ops"]):
            erros.append(f"{rot}: duas alternativas iguais")
        if q["gab"] is None:
            erros.append(f"{rot}: falta a linha '- Gabarito: C' (a letra da alternativa certa)")
            return
        if q["gab"] not in letras:
            erros.append(f"{rot}: o gabarito {q['gab']} não é uma das alternativas")
            return
        if not q["enun"]:
            erros.append(f"{rot}: enunciado vazio")
            return
        if not q["com"]:
            erros.append(f"{rot}: falta o comentário")
        if any(x["n"] == q["n"] for x in questoes):
            erros.append(f"{rot}: número repetido (a segunda foi ignorada)")
            return
        questoes.append(q)

    for linha in RE_COBERTURA.sub("", texto).replace("\r\n", "\n").split("\n"):
        mq = RE_QUESTAO_ME.match(linha)
        if mq:
            fechar(atual)
            banca = BANCAS_ME.get(mq.group(3).strip().lower())
            if banca is None:
                erros.append(f"M{int(mq.group(1)):03d}: banca '{mq.group(3).strip()}' (use CEBRASPE ou FGV)")
                banca = "C"
            atual = {"n": int(mq.group(1)), "dif": mq.group(2).strip().lower(), "banca": banca,
                     "sec": mq.group(4).strip(), "enun": [], "ops": [], "gab": None, "com": [],
                     "fase": "e"}
            continue
        if linha.startswith("## "):
            erros.append(f"título fora do formato '## M001 · médio · FGV · Seção': {linha[:60]}")
            fechar(atual)
            atual = None
            continue
        if atual is None:
            continue
        s = linha.strip()
        rot = f"M{atual['n']:03d}"
        mo = RE_OPCAO_ME.match(s)
        if mo and atual["fase"] in ("e", "o"):
            atual["ops"].append((mo.group(1), mo.group(2)))
            atual["fase"] = "o"
            continue
        mg = RE_GABARITO_ME.match(s)
        if mg and atual["fase"] in ("e", "o"):
            atual["gab"] = mg.group(1).upper()
            atual["fase"] = "g"
            continue
        mc = RE_COMENTARIO.match(s)
        if mc and atual["fase"] == "g":
            atual["com"].append(mc.group(1))
            atual["fase"] = "c"
            continue
        if atual["fase"] == "e":
            atual["enun"].append(linha)
        elif atual["fase"] == "c":
            atual["com"].append(linha)
        elif s:
            erros.append(f"{rot}: texto solto entre as alternativas, o gabarito e o comentário: {s[:50]}")
    fechar(atual)
    return cobertura, questoes, erros


# ----------------------------------------------------------------------------- Fixação em detalhes
# Pasta "ESTUDOS/<Matéria>/Feature Fixação/<assunto>/" (a matéria recebe o card "Fixação em
# detalhes"). Os PDFs de origem ficam na raiz de "Feature Fixação" (fora do git); cada assunto tem:
#
#   estrutura.md  "## Grade" (tabela Lei | CPC com os ids das linhas; "~notas", "~desce", "~sobe",
#                 "~nao" ou "—" quando a linha não existe de um lado) e uma seção por linha:
#                   ## receita-bruta · Receita bruta
#                   - Sinal: +
#                   - Nomes: Receita operacional bruta; Vendas brutas
#                   - Base: Lei 6.404/76, art. 187, I
#                   texto livre (markdown)
#                 As seções "##" sem "id · " (Diferenças, Fora da DRE...) viram blocos de texto;
#                 "## Mapa mental" é ignorada.
#   contas.md     uma seção por conta: "## Nome", "- Grupo: id", "- Entra: ...", "- Nomes: a; b",
#                 "- Obs: ...", "- Questões: F0001, F0002", "- Fonte: ...".
#   questoes.md   "## F0001 · Banca · Ano · Órgão · CE|ME", "- Fontes:", "- Prova:", "- Grupos: a, b",
#                 enunciado, "- A) ..." (ME), "- Gabarito: CERTO|ERRADO|A-E" e, depois, a resolução
#                 ("- Resolução: a caminho" enquanto não houver). Na resolução, "### Título" abre um
#                 bloco recolhível e um bloco ```dre``` vira o quadro da DRE com passo a passo:
#                   @ Conta do enunciado | valor | destino (id de grupo, fora-*, ou "ignora")
#                   > Texto do passo
#                   + Linha da DRE | valor | Conta 1; Conta 2   (contas que acendem no passo)
#                   = Subtotal | valor
#                   ! Conta; Conta                            (riscadas neste passo)
#                 Um bloco ```lanc``` vira o diário + balanço em T, montado lançamento a lançamento
#                 (ver ler_bloco_lanc): "@ Conta | valor | grupo" (saldo inicial), "> fato", "D Conta | valor | grupo",
#                 "C Conta | valor | grupo" e "= Conferência | valor"; grupo = id da estrutura ou "resultado".
#
#   Grade com mais de duas colunas (BP): cada coluna é uma versão da estrutura (linha do tempo no site).
#   O cabeçalho da tabela dá o nome das versões; "~ texto" é célula vazia com nota; os grupos levam
#   "- Lado: A|P|L|R|·" (lado do balanço) e "- Dentro: id; id" (grupos que podem contê-lo). A seção "##"
#   com o mesmo nome de uma coluna é o texto "O que mudou" daquela versão. Na seção Grade, "- Linha:",
#   "- Linhas:", "- Etapas:" e "- Quadro:" trocam os rótulos da página (o padrão é o da DRE).
#   guia.md: questão do guia ganha, na página da questão, o link para a explicação ("gd").
# O número F0001 é a identidade da questão (respostas guardadas como "fix.<assunto>:F0001").

RE_FIX_SECAO = re.compile(r"^##\s+([a-z0-9-]+)\s*·\s*(.+?)\s*$")
RE_FIX_CAMPO = re.compile(r"^-\s*(Sinal|Lado|Dentro|Nomes|Base|Grupo|Entra|Obs|Questões|Fonte|Fontes|Prova|Grupos|Gabarito|Resolução|Parte|Ensina|Linha|Linhas|Etapas|Quadro):\s*(.*?)\s*$")
RE_FIX_QUESTAO = re.compile(r"^##\s+F(\d{4})\s*·\s*([^·]+?)\s*·\s*([^·]*?)\s*·\s*([^·]*?)\s*·\s*(CE|ME)\s*$")
RE_FIX_GUIA = re.compile(r"^##\s+(\d+)\s*·\s*(F\d{4})\s*·\s*(.+?)\s*$")
RE_FIX_OPCAO = re.compile(r"^-\s*([A-E])\)\s*(.*?)\s*$")
FIX_ESPECIAIS = ("~notas", "~desce", "~sobe", "~nao", "—", "-", "")


def fix_especial(x: str) -> bool:
    """Célula da grade sem grupo: as marcas fixas e as notas livres ("~ texto")."""
    return x in FIX_ESPECIAIS or x.startswith("~ ")


def secoes_h2(texto: str) -> list[tuple[str, list[str]]]:
    """[(título "##", linhas)] fora de blocos de código; o que vem antes do primeiro "##" é ignorado."""
    texto = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", "", texto)  # restos de PDF travam o inline
    secoes, atual, cerca = [], None, False
    for linha in texto.replace("\r\n", "\n").split("\n"):
        if RE_CERCA.match(linha):
            cerca = not cerca
        if not cerca and linha.startswith("## "):
            atual = (linha, [])
            secoes.append(atual)
        elif atual is not None:
            atual[1].append(linha)
    return secoes


def campos_iniciais(linhas: list[str]) -> tuple[dict, list[str]]:
    """Campos "- Nome: valor" do início da seção e o resto das linhas."""
    campos, k = {}, 0
    while k < len(linhas):
        s = linhas[k].strip()
        m = RE_FIX_CAMPO.match(s)
        if m and m.group(1) not in ("Gabarito", "Resolução"):
            campos[m.group(1)] = m.group(2)
        elif s:
            break
        k += 1
    return campos, linhas[k:]


def lista_pv(texto: str) -> list[str]:
    return [x.strip() for x in re.split(r"\s*;\s*", texto or "") if x.strip()]


def ler_bloco_dre(texto: str, avisar) -> dict:
    """Bloco ```dre``` de uma resolução: itens do enunciado e passos com as linhas da DRE."""
    itens, passos = [], []
    for linha in texto.split("\n"):
        s = linha.strip()
        if not s or s.startswith("#"):
            continue
        sinal, resto = s[0], s[1:].strip()
        partes = [x.strip() for x in resto.split("|")]
        if sinal == "@":
            itens.append({"n": partes[0], "v": partes[1] if len(partes) > 1 else "",
                          "g": partes[2] if len(partes) > 2 else ""})
        elif sinal == ">":
            passos.append({"t": resto, "l": [], "x": []})
        elif sinal in "+=!":
            if not passos:
                passos.append({"t": "", "l": [], "x": []})
            if sinal == "!":
                passos[-1]["x"].extend(lista_pv(resto))
            else:
                passos[-1]["l"].append({"s": sinal, "r": partes[0],
                                        "v": partes[1] if len(partes) > 1 else "",
                                        "de": lista_pv(partes[2]) if len(partes) > 2 else []})
        else:
            avisar(f"linha do bloco dre não reconhecida: {s[:50]}")
    nomes = {i["n"] for i in itens}
    for p in passos:
        for ref in p["x"] + [d for l in p["l"] for d in l["de"]]:
            if itens and ref not in nomes:
                avisar(f"bloco dre: '{ref}' não está entre os itens (@)")
    return {"itens": itens, "passos": passos}


def ler_bloco_lanc(texto: str, avisar) -> dict:
    """Bloco ```lanc``` (lançamentos de uma resolução do BP), desenhado como diário + balanço em T:
         @ Conta | valor | grupo        saldo antes dos fatos (grupo = id da estrutura ou "resultado")
         > Texto do fato e do raciocínio  (abre um passo)
         D Conta | valor | grupo        débito do passo
         C Conta | valor | grupo        crédito do passo
         = Rótulo | valor               conferência mostrada no passo (total de um grupo, por exemplo)
       Os saldos são somados no navegador pela natureza do grupo (ativo: D − C; passivo e PL: C − D)."""
    saldos, passos = [], []
    for linha in texto.split("\n"):
        s = linha.strip()
        if not s or s.startswith("#"):
            continue
        sinal, resto = s[0], s[1:].strip()
        partes = [x.strip() for x in resto.split("|")]
        item = {"n": partes[0], "v": partes[1] if len(partes) > 1 else "", "g": partes[2] if len(partes) > 2 else ""}
        if sinal == "@":
            saldos.append(item)
        elif sinal == ">":
            passos.append({"t": resto, "d": [], "c": [], "q": []})
        elif sinal in "DC=" and len(s) > 1 and s[1] == " ":
            if not passos:
                passos.append({"t": "", "d": [], "c": [], "q": []})
            passos[-1]["d" if sinal == "D" else "c" if sinal == "C" else "q"].append(item)
        else:
            avisar(f"linha do bloco lanc não reconhecida: {s[:50]}")
    for p in passos:
        num = lambda v: float(re.sub(r"[^\d,-]", "", v).replace(",", ".") or 0)
        try:
            dd, cc = sum(num(x["v"]) for x in p["d"]), sum(num(x["v"]) for x in p["c"])
        except ValueError:
            dd = cc = 0
        if abs(dd - cc) > 0.005:
            avisar(f"bloco lanc: débitos ({dd:g}) e créditos ({cc:g}) diferentes no passo '{p['t'][:40]}'")
    return {"tipo": "lanc", "saldos": saldos, "passos": passos}


def html_fixacao(r: "Renderizador", linhas: list[str], avisar) -> tuple[str, list[dict]]:
    """Markdown de um trecho da Fixação em HTML; blocos ```dre``` e ```lanc``` saem como <div class="fx-dre">."""
    partes, dres, buf, i = [], [], [], 0
    while i < len(linhas):
        m = RE_CERCA.match(linhas[i])
        if m and m.group(2) in ("dre", "lanc"):
            j = i + 1
            while j < len(linhas) and not RE_CERCA.match(linhas[j]):
                j += 1
            partes.append(r.blocos(ler_blocos(buf)))
            buf = []
            corpo = "\n".join(linhas[i + 1:j])
            dres.append(ler_bloco_dre(corpo, avisar) if m.group(2) == "dre" else ler_bloco_lanc(corpo, avisar))
            partes.append(f'<div class="fx-dre" data-k="{len(dres) - 1}"></div>')
            i = j + 1
            continue
        buf.append(linhas[i])
        i += 1
    partes.append(r.blocos(ler_blocos(buf)))
    h = "\n".join(p for p in partes if p)
    vazou = RE_VAZOU.search(texto_de_html(h))
    if vazou:
        avisar(f"marcação não convertida ({vazou.group(0)!r})")
    return h, dres


def carregar_fixacao(base: "Base", materia: dict, pasta: Path) -> dict:
    rel = pasta.relative_to(BASE).as_posix()
    aid = slug(pasta.name)
    doc = {"id": f"{materia['id']}.fix.{aid}", "tipo": "fix", "caminho": f"{rel}/estrutura.md",
           "pasta_abs": pasta, "materia": materia["id"], "materiaNome": materia["nome"]}

    def avisador(arquivo: str, prefixo: str = ""):
        d = dict(doc, caminho=f"{rel}/{arquivo}")
        return lambda msg: base.aviso(d, prefixo + msg)

    # estrutura
    texto = (pasta / "estrutura.md").read_text(encoding="utf-8")
    titulo = titulo_do_md(texto) or pasta.name
    av = avisador("estrutura.md")
    grade, colunas, rotulos, grupos, blocos_texto = [], [], {}, {}, []
    for cab, linhas in secoes_h2(texto):
        nome = cab[3:].strip()
        m = RE_FIX_SECAO.match(cab)
        if nome.lower() == "grade":
            for ln in linhas:  # rótulos opcionais da página: "- Linha:", "- Etapas:", "- Quadro:"
                mc = RE_FIX_CAMPO.match(ln.strip())
                if mc and mc.group(1) in ("Linha", "Linhas", "Etapas", "Quadro"):
                    rotulos[mc.group(1).lower()] = mc.group(2)
            for b in ler_blocos(linhas):
                if b["t"] == "tabela":
                    n = max(2, len(b["cab"]))
                    colunas = [texto_de_html(c).strip() if "<" in c else c.strip() for c in b["cab"]][:n]
                    grade = [[c.strip() for c in (ln + [""] * n)[:n]] for ln in b["linhas"]]
            continue
        if chave_secao(nome) == chave_secao(TITULO_MAPA):
            continue
        r = Renderizador(base, doc)
        if m:
            campos, resto = campos_iniciais(linhas)
            h, _ = html_fixacao(r, resto, av)
            grupos[m.group(1)] = {"t": m.group(2), "s": campos.get("Sinal", ""),
                                  "l": campos.get("Lado", ""), "d": lista_pv(campos.get("Dentro", "")),
                                  "n": lista_pv(campos.get("Nomes", "")),
                                  "b": r.inline(campos.get("Base", ""), False), "h": h}
        else:
            h, _ = html_fixacao(r, linhas, av)
            blocos_texto.append({"t": nome, "h": h})
    if not grade:
        av("falta a seção '## Grade' com a tabela Lei | CPC")
    for linha_g in grade:
        for x in linha_g:
            if not fix_especial(x) and x not in grupos:
                av(f"Grade: linha '{x}' sem seção '## {x} · Título'")
    for gid, g in grupos.items():
        for d in g["d"]:
            if d not in grupos:
                av(f"{gid}: 'Dentro: {d}' não é um grupo da estrutura")

    # contas
    contas = []
    pc = pasta / "contas.md"
    if pc.is_file():
        av = avisador("contas.md")
        for cab, linhas in secoes_h2(pc.read_text(encoding="utf-8")):
            campos, resto = campos_iniciais(linhas)
            nome = cab[3:].strip()
            g = campos.get("Grupo", "")
            if g not in grupos:
                av(f"conta '{nome[:40]}': grupo '{g}' não existe na estrutura")
            contas.append({"t": nome, "g": g, "e": campos.get("Entra", ""),
                           "n": lista_pv(campos.get("Nomes", "")), "o": campos.get("Obs", ""),
                           "q": [x.strip() for x in campos.get("Questões", "").split(",") if x.strip()],
                           "a": bool(campos.get("Fonte"))})

    # questões
    questoes = []
    pq = pasta / "questoes.md"
    if pq.is_file():
        vistos = set()
        for cab, linhas in secoes_h2(pq.read_text(encoding="utf-8")):
            mq = RE_FIX_QUESTAO.match(cab)
            if not mq:
                avisador("questoes.md")(f"título fora do formato '## F0001 · Banca · Ano · Órgão · CE': {cab[:60]}")
                continue
            f = f"F{mq.group(1)}"
            av = avisador("questoes.md", f + ": ")
            if f in vistos:
                av("número repetido (a segunda foi ignorada)")
                continue
            vistos.add(f)
            tipo = mq.group(5)
            campos, resto = campos_iniciais(linhas)
            enun, ops, gab, res, fase = [], [], None, [], "e"
            for linha in resto:
                s = linha.strip()
                if fase in ("e", "o"):
                    mo = RE_FIX_OPCAO.match(s)
                    if mo and tipo == "ME":
                        ops.append((mo.group(1), mo.group(2)))
                        fase = "o"
                        continue
                    mg = re.match(r"^-\s*Gabarito:\s*(CERTO|ERRADO|[A-E])\b", s, re.I)
                    if mg:
                        gab = mg.group(1).upper()
                        fase = "g"
                        continue
                    if fase == "o" and s:
                        av(f"texto solto depois das alternativas: {s[:50]}")
                        continue
                    enun.append(linha)
                else:
                    res.append(linha)
            if tipo == "CE":
                gab = {"CERTO": "C", "ERRADO": "E"}.get(gab or "", None)
            if gab is None:
                av("falta a linha '- Gabarito: ...' (CERTO/ERRADO ou a letra)")
                continue
            if tipo == "ME":
                letras = [x[0] for x in ops]
                if letras not in (list("ABCD"), list("ABCDE")):
                    av(f"alternativas {''.join(letras) or 'ausentes'} (use A-D ou A-E, em ordem)")
                elif gab not in letras:
                    av(f"o gabarito {gab} não é uma das alternativas")
            while res and not res[0].strip():
                res.pop(0)
            pendente = bool(res) and re.match(r"^-\s*Resolução:\s*a caminho", res[0].strip(), re.I)
            if res and re.match(r"^-\s*Resolução:\s*$", res[0].strip()):
                res = res[1:]
            r = Renderizador(base, dict(doc, caminho=f"{rel}/questoes.md"))
            e_html, _ = html_fixacao(r, enun, av)
            secoes, dres = secoes_fixacao(r, res, av) if res and not pendente else ([], [])
            gr =[x.strip() for x in campos.get("Grupos", "").split(",") if x.strip()]
            for g in gr:
                if g not in grupos and g != "estrutura":
                    av(f"grupo '{g}' não existe na estrutura")
            questoes.append({
                "id": f"fix.{aid}:{f}", "f": f, "b": mq.group(2).strip(), "a": mq.group(3).strip(),
                "or": mq.group(4).strip(), "tp": tipo, "p": campos.get("Prova", ""),
                "fs": campos.get("Fontes", ""), "gr": gr, "e": e_html,
                "o": [r.inline(" ".join(t.split()), False) for _, t in ops] if tipo == "ME" else None,
                "g": gab, "r": secoes, "dre": dres})

    # guia: questões-modelo explicadas do enunciado à resposta (## 01 · F0003 · Título, com "- Parte:" e "- Ensina:")
    guia = []
    pg = pasta / "guia.md"
    if pg.is_file():
        av = avisador("guia.md")
        existentes = {q["f"] for q in questoes}
        vistos = set()
        for cab, linhas in secoes_h2(pg.read_text(encoding="utf-8")):
            mg = RE_FIX_GUIA.match(cab)
            if not mg:
                av(f"título fora do formato '## 01 · F0001 · Título': {cab[:60]}")
                continue
            f = mg.group(2)
            if f not in existentes:
                av(f"{f}: questão não existe em questoes.md")
                continue
            if f in vistos:
                av(f"{f}: repetida no guia")
                continue
            vistos.add(f)
            campos, resto = campos_iniciais(linhas)
            r = Renderizador(base, dict(doc, caminho=f"{rel}/guia.md"))
            secoes, dres = secoes_fixacao(r, resto, avisador("guia.md", f + ": "))
            guia.append({"n": int(mg.group(1)), "f": f, "id": f"fix.{aid}:{f}", "t": r.inline(mg.group(3), False),
                         "p": campos.get("Parte", ""), "en": lista_pv(campos.get("Ensina", "")),
                         "r": secoes, "dre": dres})
    def conferir_lanc(dres, avisar):
        for b in dres:
            if b.get("tipo") != "lanc":
                continue
            for it in b["saldos"] + [x for p in b["passos"] for x in p["d"] + p["c"]]:
                if it["g"] not in grupos and it["g"] != "resultado":
                    avisar(f"bloco lanc: grupo '{it['g']}' de '{it['n'][:30]}' não existe na estrutura")
    for q in questoes:
        conferir_lanc(q["dre"], avisador("questoes.md", q["f"] + ": "))
    for x in guia:
        conferir_lanc(x["dre"], avisador("guia.md", x["f"] + ": "))
    guia_de = {x["f"]: x["n"] for x in guia}
    for q in questoes:  # questão que também está no guia: a página da questão oferece o link
        if q["f"] in guia_de:
            q["gd"] = guia_de[q["f"]]
    return {"id": aid, "titulo": titulo, "grade": grade, "colunas": colunas, "rot": rotulos,
            "grupos": grupos, "textos": blocos_texto,
            "contas": contas, "questoes": questoes, "guia": guia}


def secoes_fixacao(r: "Renderizador", linhas: list[str], avisar) -> tuple[list[dict], list[dict]]:
    """Texto de resolução (ou do guia) cortado nas seções ###; os blocos dre ganham numeração única."""
    atual = {"t": "", "l": []}
    blocos_sec = [atual]
    cerca = False
    for linha in linhas:
        if RE_CERCA.match(linha):
            cerca = not cerca
        mh = re.match(r"^###\s+(.*?)\s*$", linha)
        if mh and not cerca:
            atual = {"t": mh.group(1), "l": []}
            blocos_sec.append(atual)
        else:
            atual["l"].append(linha)
    secoes, dres = [], []
    for b in blocos_sec:
        if not b["t"] and not "".join(b["l"]).strip():
            continue
        h, ds = html_fixacao(r, b["l"], avisar)
        for k in range(len(ds)):
            h = h.replace(f'data-k="{k}"', f'data-k="n{len(dres) + k}"', 1)
        dres.extend(ds)
        secoes.append({"t": r.inline(b["t"], False) if b["t"] else "", "h": h.replace('data-k="n', 'data-k="')})
    return secoes, dres


# ----------------------------------------------------------------------------- Classificação de contas
# Jogo da Fixação (pasta "Feature Fixação/classificacao/", arquivo jogo.md): aparece uma conta (só o
# nome, ou o nome com uma história) e o leitor a classifica em todas as dimensões de JOGO_DIMS.
#   ## id · Nome-padrão                      um conceito = uma classificação
#   - Classe: tipo · grupo · natureza · normal|retificadora · prazo · subgrupo   ("-" = não se aplica)
#   - Nomes: a; b; c                          cada nome vira uma carta (só o nome)
#   - Depende: prazo; subgrupo                dimensões que o nome sozinho não decide (só as histórias perguntam)
#   - Aceita: prazo=circulante                resposta alternativa válida (divergência explicada no Por quê)
#   - Por quê: texto                          - Liga: bp:rlp | dre:cmv      - Questões: F0001, F0002
#   ### Histórias
#   - Nome mostrado | caso curto (F0123)      cada história vira uma carta
# A retificadora é classificada no grupo que reduz. O id da carta ("<conceito>:<hash do texto>") guarda
# as respostas no navegador (chave "classif"); não mude o texto de uma carta sem necessidade.
# A linha "<!-- jogo: dfc -->" troca as fileiras (JOGOS): o jogo de fluxo de caixa (classificacao-dfc/)
# tem "Classe: atividade · caixa · ajuste" ("-" no ajuste = a fileira não conta na carta), conceitos com
# prefixo "dfc-" (os ids são únicos entre os jogos, porque o progresso é um só) e questões do caderno de
# DFC, que aparecem só como número.

JOGO_DIMS = [
    ("tipo", "Tipo", [("patrimonial", "Patrimonial"), ("resultado", "Resultado")]),
    ("grupo", "Grupo", [("ativo", "Ativo"), ("passivo", "Passivo"), ("pl", "PL"),
                        ("receita", "Receita"), ("despesa", "Despesa ou custo")]),
    ("natureza", "Natureza", [("devedora", "Devedora"), ("credora", "Credora")]),
    ("retificadora", "Retificadora", [("normal", "Não"), ("retificadora", "Sim")]),
    ("prazo", "Prazo", [("circulante", "Circulante"), ("nao-circulante", "Não circulante")]),
    ("subgrupo", "Subgrupo", []),  # opções conforme o grupo (JOGO_SUB)
]
JOGO_SUB = {
    "anc": [("rlp", "Realizável a longo prazo"), ("investimentos", "Investimentos"),
            ("imobilizado", "Imobilizado"), ("intangivel", "Intangível")],
    "pl": [("capital-social", "Capital social"), ("reservas-capital", "Reservas de capital"),
           ("ajustes-avaliacao", "Ajustes de avaliação patrimonial"), ("reservas-lucros", "Reservas de lucros"),
           ("acoes-tesouraria", "Ações em tesouraria"), ("lucros-prejuizos", "Lucros ou prejuízos acumulados"),
           ("reservas-reavaliacao", "Reservas de reavaliação"), ("nao-controladores", "Participação de não controladores")],
    "dre": [("receita-bruta", "Receita bruta"), ("deducoes", "Deduções da receita"), ("cmv", "Custo (CMV, CPV, CSP)"),
            ("despesas-vendas", "Despesas com vendas"), ("despesas-administrativas", "Despesas administrativas"),
            ("outras-operacionais", "Outras receitas e despesas operacionais"), ("equivalencia", "Equivalência patrimonial"),
            ("resultado-financeiro", "Resultado financeiro"), ("outras-receitas-despesas", "Outras receitas e despesas (não operacionais)"),
            ("ir-csll", "IR e CSLL"), ("participacoes", "Participações no resultado"),
            ("descontinuadas", "Operações descontinuadas")],
}
DFC_DIMS = [
    ("atividade", "Atividade", [("operacional", "Operacional"), ("investimento", "Investimento"),
                                ("financiamento", "Financiamento"), ("nenhuma", "Nenhuma das três")]),
    ("caixa", "Caixa e equivalentes", [("aumenta", "Aumenta"), ("diminui", "Diminui"), ("neutro", "Não altera")]),
    ("ajuste", "Ajuste no lucro líquido (método indireto)",
     [("soma", "Soma"), ("subtrai", "Subtrai"), ("nao-ajusta", "Não ajusta")]),
]
RE_JOGO_TIPO = re.compile(r"<!--\s*jogo:\s*([a-z]+)\s*-->")
RE_JOGO_CAMPO = re.compile(r"^-\s*(Classe|Nomes|Depende|Aceita|Por quê|Liga|Questões|Fonte):\s*(.*?)\s*$")


def jogo_sub_de(cl: dict) -> str:
    """Lista de subgrupos que cabe na classe ("anc", "pl", "dre") ou "" quando não há subgrupo."""
    if cl["tipo"] == "resultado":
        return "dre"
    if cl["grupo"] == "pl":
        return "pl"
    if cl["grupo"] == "ativo" and cl["prazo"] == "nao-circulante":
        return "anc"
    return ""


def jogo_conferir_classe(cl: dict) -> list[str]:
    """Combinações impossíveis e natureza incoerente com o grupo e a retificadora."""
    erros, ok = [], {k: {v for v, _ in ops} for k, _, ops in JOGO_DIMS}
    for k in ("tipo", "grupo", "natureza", "retificadora"):
        if cl[k] not in ok[k]:
            erros.append(f"{k} '{cl[k]}' inválido")
    if erros:
        return erros
    if (cl["tipo"] == "patrimonial") != (cl["grupo"] in ("ativo", "passivo", "pl")):
        erros.append(f"grupo '{cl['grupo']}' não combina com o tipo '{cl['tipo']}'")
    if cl["grupo"] in ("ativo", "passivo"):
        if cl["prazo"] not in ok["prazo"]:
            erros.append("ativo e passivo pedem o prazo (circulante ou nao-circulante)")
    elif cl["prazo"] != "-":
        erros.append(f"'{cl['grupo']}' não tem prazo (use -)")
    lista = jogo_sub_de(cl)
    if lista:
        if cl["subgrupo"] not in {v for v, _ in JOGO_SUB[lista]}:
            erros.append(f"subgrupo '{cl['subgrupo']}' não é de {lista.upper()}")
    elif cl["subgrupo"] != "-":
        erros.append(f"subgrupo '{cl['subgrupo']}' sem lugar nesta classe (use -)")
    credora = cl["grupo"] in ("passivo", "pl", "receita")
    if cl["retificadora"] == "retificadora":
        credora = not credora
    if cl["natureza"] != ("credora" if credora else "devedora"):
        erros.append(f"natureza '{cl['natureza']}' incoerente com {cl['grupo']} {cl['retificadora']}")
    return erros


def dfc_conferir_classe(cl: dict) -> list[str]:
    erros = [f"{k} '{cl[k]}' inválido" for k, _, ops in DFC_DIMS
             if cl[k] not in {v for v, _ in ops} and not (k == "ajuste" and cl[k] == "-")]
    if not erros and cl["atividade"] != "nenhuma" and cl["caixa"] == "neutro":
        erros.append("quem é fluxo de uma atividade aumenta ou diminui o caixa")
    return erros


JOGOS = {
    "contas": {"titulo": "Classificação de contas", "dims": JOGO_DIMS, "sub": JOGO_SUB,
               "conferir": jogo_conferir_classe, "refs": "bp"},
    "dfc": {"titulo": "Fluxo de caixa (DFC)", "dims": DFC_DIMS, "sub": {},
            "conferir": dfc_conferir_classe, "refs": "dfc"},
}


def carregar_jogo_classificacao(base: "Base", materia: dict, pasta: Path, outros: list[dict]) -> dict:
    rel = pasta.relative_to(BASE).as_posix()
    aid = slug(pasta.name)
    doc = {"id": f"{materia['id']}.fix.{aid}", "tipo": "fix", "caminho": f"{rel}/jogo.md",
           "pasta_abs": pasta, "materia": materia["id"], "materiaNome": materia["nome"]}
    av = lambda msg: base.aviso(doc, msg)
    texto = (pasta / "jogo.md").read_text(encoding="utf-8")
    mt_tipo = RE_JOGO_TIPO.search(texto)
    tipo = mt_tipo.group(1) if mt_tipo else "contas"
    if tipo not in JOGOS:
        av(f"tipo de jogo desconhecido: {tipo}")
        tipo = "contas"
    regras = JOGOS[tipo]
    titulo = titulo_do_md(texto) or regras["titulo"]
    grupos_de = {o["id"]: o["grupos"] for o in outros}
    existentes = {o["id"]: {q["f"] for q in o["questoes"]} for o in outros}

    def ref_q(x: str) -> list:
        """"F0123" = caderno Contabilidade (bp/); "DRE:F0123" = caderno de DRE (dre/). Link só se a questão está na base."""
        a_q, f = ("dre", x[4:]) if x.startswith("DRE:") else (regras["refs"], x)
        return [x, a_q if f in existentes.get(a_q, set()) else "", f]
    r = Renderizador(base, doc)
    dims = [k for k, _, _ in regras["dims"]]
    contas, cartas, ids, nome_de = [], [], set(), {}
    for cab, linhas in secoes_h2(texto):
        m = RE_FIX_SECAO.match(cab)
        if not m:
            av(f"título fora do formato '## id · Nome': {cab[:60]}")
            continue
        cid, nome = m.group(1), m.group(2)
        if cid in ids:
            av(f"{cid}: id repetido (o segundo foi ignorado)")
            continue
        ids.add(cid)
        campos, historias, em_hist = {}, [], False
        for ln in linhas:
            s = ln.strip()
            if re.match(r"^###\s+Hist", s, re.I):
                em_hist = True
                continue
            if not s or s.startswith("<!--"):
                continue
            if em_hist:
                if s.startswith("- "):
                    historias.append(s[2:].strip())
                elif historias:
                    historias[-1] += " " + s
                continue
            mc = RE_JOGO_CAMPO.match(s)
            if mc:
                campos[mc.group(1)] = mc.group(2)
            else:
                av(f"{cid}: linha não reconhecida: {s[:50]}")
        partes = [x.strip() for x in campos.get("Classe", "").split("·")]
        if len(partes) != len(dims):
            av(f"{cid}: 'Classe' precisa de {len(dims)} posições ({' · '.join(dims)})")
            continue
        cl = dict(zip(dims, partes))
        for e in regras["conferir"](cl):
            av(f"{cid}: {e}")
        dep = lista_pv(campos.get("Depende", ""))
        for d in dep:
            if d not in dims:
                av(f"{cid}: 'Depende: {d}' não é uma dimensão ({', '.join(dims)})")
        if "prazo" in dep and "subgrupo" not in dep and tipo == "contas" and jogo_sub_de(cl) == "anc":
            dep.append("subgrupo")  # sem o prazo, o subgrupo do ANC também fica em aberto
        aceita = {}
        for item in lista_pv(campos.get("Aceita", "")):
            k, _, v = item.partition("=")
            k, v = k.strip(), v.strip()
            if k not in dims or not v:
                av(f"{cid}: 'Aceita: {item}' fora do formato dimensão=valor")
                continue
            aceita.setdefault(k, []).append(v)
        liga = campos.get("Liga", "")
        if liga:
            a_l, _, g_l = liga.partition(":")
            if g_l not in grupos_de.get(a_l, {}):
                av(f"{cid}: 'Liga: {liga}' não é um grupo de bp/ ou dre/")
                liga = ""
        qs = [x.strip() for x in campos.get("Questões", "").split(",") if x.strip()]
        conta = {"id": cid, "t": nome, "c": cl, "dep": dep, "ac": aceita,
                 "pq": r.inline(campos.get("Por quê", ""), False), "lg": liga,
                 "q": [ref_q(f) for f in qs], "n": [], "h": []}
        nomes = lista_pv(campos.get("Nomes", ""))
        if not nomes and not historias:  # conta só com histórias vale (o nome sozinho não existe nas fontes)
            av(f"{cid}: sem 'Nomes' nem histórias")
        vistos = set()
        for n in nomes:
            k = sem_acentos(n).lower()
            if k in vistos:
                av(f"{cid}: nome repetido '{n}'")
                continue
            vistos.add(k)
            outro = nome_de.get(k)
            if outro and outro[1] != cl and not dep and not outro[2]:
                av(f"{cid}: '{n}' também está em {outro[0]} com outra classe (marque 'Depende')")
            nome_de.setdefault(k, (cid, cl, dep))
            kid = f"{cid}:{resumo_hash(k)[:8]}"
            conta["n"].append(n)
            cartas.append({"id": kid, "k": cid, "n": n, "s": ""})
        for h in historias:
            mt = re.match(r"^(.*?)\s*\|\s*(.+?)\s*$", h)
            if not mt:
                av(f"{cid}: história sem 'Conta | caso': {h[:50]}")
                continue
            caso, fs = mt.group(2), []
            mf = re.search(r"\s*\(((?:(?:DRE:)?F\d{4}[,;\s]*)+)\)\s*$", caso)
            if mf:
                fs = re.findall(r"(?:DRE:)?F\d{4}", mf.group(1))
                caso = caso[:mf.start()].rstrip()
            kid = f"{cid}:h{resumo_hash(sem_acentos(mt.group(1) + '|' + caso).lower())[:8]}"
            conta["h"].append(kid)
            cartas.append({"id": kid, "k": cid, "n": mt.group(1), "s": r.inline(caso, False),
                           "f": [ref_q(f) for f in fs]})
        contas.append(conta)
    vistos_c = set()
    for c in cartas:
        if c["id"] in vistos_c:
            av(f"{c['k']}: carta repetida '{c['n'][:40]}'")
        vistos_c.add(c["id"])
    usados = base.ids_jogos = getattr(base, "ids_jogos", {})
    for cid in sorted(ids):
        if cid in usados:
            av(f"{cid}: id já usado em {usados[cid]} (o progresso dos dois se misturaria)")
        usados.setdefault(cid, aid)
    opcoes = {k: [list(o) for o in ops] for k, _, ops in regras["dims"]}
    return {"id": aid, "tipo": "jogo", "jogo": tipo, "titulo": titulo, "contas": contas, "cartas": cartas,
            "dims": [[k, t] for k, t, _ in regras["dims"]], "ops": opcoes,
            "sub": {k: [list(o) for o in v] for k, v in regras["sub"].items()},
            "questoes": [], "grupos": {}, "guia": []}


def paragrafos_html(r: "Renderizador", md: str) -> str:
    blocos = [" ".join(x.split()) for x in re.split(r"\n\s*\n", md) if x.strip()]
    return "".join(f"<p>{r.inline(b, False)}</p>" for b in blocos)


def arquivo_de_questoes(tema: dict, me: bool = False) -> str:
    pasta = PASTA_QUESTOES_ME if me else PASTA_QUESTOES
    return f"{tema['materiaNome']}/{pasta}/{posixpath.basename(tema['caminho'])}"


def questoes_pendentes(base: "Base", filtro: str = "", me: bool = False) -> str:
    """Só o texto que ainda não virou questão: seções novas ou alteradas desde a última cobertura
    (e a lista curta das questões que já citam essas seções, para conferir e não repetir).
    Com me=True, olha as questões de múltipla escolha em vez das de Certo ou Errado."""
    alvo = chave_secao(filtro)
    saida = []
    chave_q, chave_cob, prefixo = ("questoes_me", "cobertura_me", "M") if me else ("questoes", "cobertura", "Q")
    for d in base.docs:
        if alvo and alvo not in chave_secao(d["materiaNome"]):
            continue
        cob = d.get(chave_cob, {})
        secoes = secoes_do_tema(d["md"])
        pend = [s for s in secoes if cob.get(s["t"]) != s["hash"]]
        atuais = {s["t"] for s in secoes}
        removidas = [nome for nome in cob if nome not in atuais]
        if not pend and not removidas:
            continue
        mae = {chave_secao(d["titulo"]): INICIO_TEMA}  # o título do tema = texto antes da 1ª seção
        for s in secoes:
            mae[chave_secao(s["t"])] = s["t"]
            for sub in s["subs"]:
                mae.setdefault(chave_secao(sub), s["t"])
        qs = d.get(chave_q, [])
        ultima = max([q["n"] for q in qs], default=0)
        nomes_pend = {s["t"] for s in pend}
        saida.append(f"\n{'=' * 78}\nTEMA: {d['titulo']}  ({d['caminho']})")
        por_banca = ""
        if me and qs:
            por_banca = (f" ({sum(1 for q in qs if q['banca'] == 'C')} CEBRASPE, "
                         f"{sum(1 for q in qs if q['banca'] == 'F')} FGV)")
        saida.append(f"Arquivo de questões: ESTUDOS/{arquivo_de_questoes(d, me)}"
                     + (f"  ({len(qs)} questões{por_banca}; próxima: {prefixo}{ultima + 1:03d})" if qs
                        else "  (ainda não existe: criar)"))
        if removidas:
            saida.append("Seções que saíram do tema (confira as questões que as citam): "
                         + "; ".join(removidas))
        saida.append("Seções novas ou alteradas: " + "; ".join(s["t"] for s in pend))
        ligadas = [q for q in qs if mae.get(chave_secao(q["sec"]), q["sec"]) in nomes_pend
                   or q["sec"] in removidas or chave_secao(q["sec"]) not in mae]
        if ligadas:
            saida.append("Questões que já existem nessas seções (confira se continuam certas; "
                         "não repita):")
            for q in ligadas:
                enun = " ".join(q["enun"].split())
                if me:
                    saida.append(f"  - M{q['n']:03d} · {q['dif']} · {'FGV' if q['banca'] == 'F' else 'CEBRASPE'}"
                                 f" · {q['sec']} · gabarito {q['gab']} · {enun[:150]}")
                else:
                    saida.append(f"  - Q{q['n']:03d} · {q['dif']} · {q['sec']} · "
                                 f"{'CERTO' if q['gab'] == 'C' else 'ERRADO'} · {enun[:150]}")
        for s in pend:
            saida.append(f"\n--- seção: {s['t']} ---\n{s['texto']}")
    if not saida:
        return ("Nada pendente: as questões de múltipla escolha cobrem todo o texto atual dos temas."
                if me else "Nada pendente: as questões turbo cobrem todo o texto atual dos temas.")
    return "\n".join(saida).strip() + "\n"


def cobrir(base: "Base", alvos: list[str]) -> list[str]:
    """Grava no arquivo de questões o hash atual de cada seção do tema (depois de fazer as
    questões do texto pendente)."""
    msgs = []
    for alvo in alvos:
        rel = alvo.replace("\\", "/").strip().strip("/")
        for prefixo in ("ESTUDOS/",):
            if rel.startswith(prefixo):
                rel = rel[len(prefixo):]
        partes = rel.split("/")
        me = len(partes) > 2 and partes[1] == PASTA_QUESTOES_ME
        tema = next((d for d in base.docs if d["materiaNome"] == partes[0]
                     and posixpath.basename(d["caminho"]) == partes[-1]), None)
        if tema is None:
            msgs.append(f"{alvo}: tema não encontrado (use '<Matéria>/{PASTA_QUESTOES}/<tema>.md' "
                        f"ou '<Matéria>/{PASTA_QUESTOES_ME}/<tema>.md')")
            continue
        caminho = BASE / arquivo_de_questoes(tema, me)
        if not caminho.is_file():
            msgs.append(f"{alvo}: o arquivo de questões ainda não existe")
            continue
        texto = caminho.read_text(encoding="utf-8").replace("\r\n", "\n")
        secoes = secoes_do_tema(tema["md"])
        bloco = "<!-- cobertura\n" + "".join(f"{s['t']} = {s['hash']}\n" for s in secoes) + "-->\n"
        texto = RE_COBERTURA.sub("", texto)
        linhas = texto.split("\n")
        if linhas and linhas[0].startswith("# "):
            texto = linhas[0] + "\n" + bloco + "\n".join(linhas[1:])
        else:
            texto = bloco + texto
        escrever(caminho, texto)
        msgs.append(f"{arquivo_de_questoes(tema, me)}: cobertura de {len(secoes)} seções gravada")
    return msgs


def gravar_relato(questao_id: str, motivo: str) -> str:
    """Acrescenta ao arquivo de relatos (em ENTRADA/) a questão reportada pelo leitor."""
    tema_id, _, num = questao_id.partition(":")
    caminho = localizar_doc(tema_id)
    if caminho is None or not re.fullmatch(r"[QM]\d{1,4}", num):
        raise ValueError("questão desconhecida")
    rel_tema = caminho.relative_to(BASE)
    pasta_q = PASTA_QUESTOES_ME if num[0] == "M" else PASTA_QUESTOES
    leitor = ler_questoes_me if num[0] == "M" else ler_questoes
    arq = BASE / rel_tema.parts[0] / pasta_q / caminho.name
    _, questoes, _ = leitor(arq.read_text(encoding="utf-8")) if arq.is_file() else ({}, [], [])
    q = next((x for x in questoes if x["n"] == int(num[1:])), None)
    enun = " ".join(q["enun"].split()) if q else "(não encontrada no arquivo)"
    agora = datetime.now().strftime("%d/%m/%Y %H:%M")
    entrada = (f"\n## {agora} · {rel_tema.parts[0]} · {caminho.stem} · {num}\n"
               f"- Arquivo: ESTUDOS/{rel_tema.parts[0]}/{pasta_q}/{caminho.name}\n"
               f"- Enunciado: {enun}\n- Motivo: {' '.join(motivo.split())}\n")
    RELATOS.parent.mkdir(parents=True, exist_ok=True)
    novo = not RELATOS.exists()
    with open(RELATOS, "a", encoding="utf-8", newline="\n") as f:
        if novo:
            f.write("# Questões turbo reportadas pelo site\n\nCada item é uma questão que o leitor "
                    "marcou como errada ou duvidosa. Conferir, corrigir o arquivo de questões e "
                    "mover este arquivo para processados/.\n")
        f.write(entrada)
    return f"{rel_tema.parts[0]}/{pasta_q}/{caminho.name} {num}"


class Base:
    def __init__(self):
        self.avisos: list[str] = []
        self.docs: list[dict] = []
        self.controle: list[dict] = []
        self.sinteticos: list[dict] = []
        self.por_caminho: dict[str, dict] = {}
        self.por_nome: dict[str, list[dict]] = {}
        self.por_pasta: dict[str, list[dict]] = {}
        self.materias: list[dict] = []
        self.materia_por_id: dict[str, dict] = {}
        self.citado_em: dict[str, set[str]] = {}
        self.docs_brutos: list[dict] = []
        self.versao, self.data = "v???", ""

    def aviso(self, doc: dict, msg: str) -> None:
        linha = f"{doc['caminho']}: {msg}"
        if linha not in self.avisos:
            self.avisos.append(linha)

    # -- referências cruzadas
    def resolver(self, ref: str, origem: dict) -> tuple[dict, str] | None:
        pasta = posixpath.dirname(origem["caminho"])
        da_raiz = ref[len("ESTUDOS/"):] if ref.startswith("ESTUDOS/") else ref
        candidatos = [posixpath.normpath(posixpath.join(pasta, ref)), posixpath.normpath(da_raiz)]
        if ref.endswith(".md"):
            for c in candidatos:
                if c in self.por_caminho:
                    d = self.por_caminho[c]
                    return d, d["titulo"]
            iguais = self.por_nome.get(posixpath.basename(ref), [])
            if len(iguais) == 1:
                return iguais[0], iguais[0]["titulo"]
            return None
        candidatos.append(posixpath.normpath(posixpath.join(posixpath.dirname(pasta), ref)))
        for c in candidatos:
            c = c.rstrip("/")
            if c in self.por_pasta:
                primeiro = self.por_pasta[c][0]
                return primeiro, primeiro["assuntoNome"] or posixpath.basename(c)
        return None

    def ligar(self, origem: dict, destino: dict) -> None:
        if origem["materia"] != "controle" and destino["id"] != origem["id"]:
            self.citado_em.setdefault(destino["id"], set()).add(origem["id"])

    def link(self, destino: dict, rotulo: str, origem: dict, secao: str | None = None) -> str:
        m = self.materia_por_id[destino["materia"]]
        sigla = f' data-sig="{m["sigla"]}"' if destino["materia"] != origem["materia"] else ""
        dica = " › ".join(x for x in (m["nome"], destino["assuntoNome"], destino["titulo"]) if x)
        alvo = destino["id"] + (f"~{secao}" if secao else "")
        return (f'<a class="xref c-{m["cor"]}" href="#{alvo}"{sigla} '
                f'title="{esc(dica)}">{esc(rotulo)}</a>')

    # -- carga
    def carregar(self) -> None:
        ordem_materias, tabela = ler_assuntos(BASE / CONTROLE / "assuntos-estudados.md")
        diario = BASE / CONTROLE / "diario-de-estudos.md"
        if diario.exists():
            texto_diario = diario.read_text(encoding="utf-8")
            m = re.search(r"Versão atual da base:\s*\*\*(v\d+)\*\*\s*\((\d{2}/\d{2}/\d{4})\)",
                          texto_diario)
            if m:
                self.versao, self.data = m.group(1), m.group(2)

        cores_livres = list(CORES_LIVRES)
        materias: dict[str, dict] = {}

        def materia(nome: str) -> dict:
            if nome not in materias:
                sigla, cor = MATERIAS.get(nome, (None, None))
                if cor is None:
                    sigla = sigla_automatica(nome)
                    cor = cores_livres.pop(0) if cores_livres else "ctrl"
                pos = ordem_materias.index(nome) if nome in ordem_materias else 1000
                materias[nome] = {"id": slug(nome), "nome": nome, "sigla": sigla, "cor": cor,
                                  "_ordem": (pos, nome)}
            return materias[nome]

        brutos = []
        for p in sorted(BASE.rglob("*.md")):
            rel = p.relative_to(BASE).as_posix()
            partes = rel.split("/")
            if len(partes) > 2 and partes[1] in PASTAS_ESPECIAIS:
                continue
            texto = p.read_text(encoding="utf-8")
            arquivo = partes[-1]
            nome = arquivo[:-3]
            if partes[0] == CONTROLE:
                materia_nome, pasta = "Controle", ""
            else:
                materia_nome = partes[0]
                pasta = "/".join(partes[1:-1])
                if len(partes) > 3:
                    self.avisos.append(f"{rel}: pasta aninhada demais; exibida como '{pasta}'")
                materia(materia_nome)
            mid = "controle" if partes[0] == CONTROLE else slug(materia_nome)
            num = re.match(r"^(\d+)\s*-\s*(.+)$", posixpath.basename(pasta)) if pasta else None
            chave = tabela.get((materia_nome, pasta, arquivo))
            md_mapa = None
            if mid != "controle":
                texto, md_mapa = separar_mapa(texto)
            doc = {
                "id": f"{mid}.{slug(nome)}",
                "tipo": "ctrl" if mid == "controle" else "tema",
                "caminho": rel,
                "pasta_abs": p.parent,
                "materia": mid,
                "materiaNome": materia_nome,
                "pasta": posixpath.join(partes[0], pasta) if pasta else partes[0],
                "assuntoNum": num.group(1) if num else "",
                "assuntoNome": (num.group(2) if num else posixpath.basename(pasta)) if pasta else "",
                "titulo": titulo_do_md(texto) or nome.replace("-", " ").capitalize(),
                "resumo_md": chave[1] if chave else "",
                "status": chave[2] if chave else "",
                "md": texto,
                "md_mapa": md_mapa,
                "hash": resumo_hash(texto),
            }
            if not titulo_do_md(texto):
                self.aviso(doc, "arquivo sem título (# ...) na primeira seção")
            if not texto.strip():
                self.aviso(doc, "arquivo vazio")
            if mid != "controle" and md_mapa is None:
                self.aviso(doc, "tema sem mapa mental (seção '## Mapa mental')")
            ordem_arquivo = chave[0] if chave else 10 ** 6
            if mid == "controle":
                pos = ORDEM_CONTROLE.index(nome) if nome in ORDEM_CONTROLE else len(ORDEM_CONTROLE)
                doc["_ordem"] = (pos, nome)
            else:
                n_pasta = int(num.group(1)) if num else 999
                doc["_ordem"] = materias[materia_nome]["_ordem"] + (n_pasta, pasta, ordem_arquivo,
                                                                     nome)
            brutos.append(doc)

        self.docs_brutos = [d for d in brutos if d["materia"] != "controle"]
        for pasta in sorted(BASE.iterdir()):
            if pasta.is_dir() and pasta.name != CONTROLE and (pasta / PASTA_SINTETICO).is_dir():
                self.carregar_sintetico(materia(pasta.name), pasta / PASTA_SINTETICO)

        self.carregar_questoes()
        self.materia_por_id = {m["id"]: m for m in materias.values()}
        self.materia_por_id["controle"] = {"id": "controle", "nome": "Controle da base",
                                           "sigla": "CTRL", "cor": "ctrl"}
        brutos.sort(key=lambda d: d["_ordem"])
        for d in brutos:
            (self.controle if d["materia"] == "controle" else self.docs).append(d)
            self.por_caminho[d["caminho"]] = d
            self.por_nome.setdefault(posixpath.basename(d["caminho"]), []).append(d)
            self.por_pasta.setdefault(d["pasta"], []).append(d)

        for mb in sorted(materias.values(), key=lambda x: x["_ordem"]):
            m = {k: v for k, v in mb.items() if k != "_ordem"}
            assuntos: list[dict] = []
            for d in (x for x in self.docs if x["materia"] == m["id"]):
                if not assuntos or assuntos[-1]["pasta"] != d["pasta"]:
                    assuntos.append({"pasta": d["pasta"], "num": d["assuntoNum"],
                                     "nome": d["assuntoNome"], "temas": []})
                assuntos[-1]["temas"].append(d["id"])
            m["assuntos"] = [{k: a[k] for k in ("num", "nome", "temas")} for a in assuntos]
            m["sintetico"] = [d["id"] for d in self.sinteticos if d["materia"] == m["id"]]
            self.materias.append(m)

    def carregar_sintetico(self, materia: dict, pasta: Path) -> None:
        """Arquivos do resumo sintético: .txt e .md, na ordem do número no início do nome."""
        rel_pasta = pasta.relative_to(BASE).as_posix()
        numeracao: dict = {}
        for p in sorted(pasta.iterdir(), key=chave_sintetico):
            if not p.is_file() or p.name.upper().startswith("LEIA-ME"):
                continue
            if p.suffix.lower() in EXTENSOES_IMAGEM:  # imagens usadas pelas partes .md
                continue
            doc = {"caminho": f"{rel_pasta}/{p.name}"}
            if p.suffix.lower() not in (".txt", ".md"):
                self.aviso(doc, "formato não lido no resumo sintético (use .txt ou .md)")
                continue
            dados = p.read_bytes()
            try:
                texto = dados.decode("utf-8-sig")
            except UnicodeDecodeError:
                texto = dados.decode("cp1252", errors="replace")
                self.aviso(doc, "arquivo não está em UTF-8; lido como Windows-1252 (confira os "
                                "acentos e salve em UTF-8)")
            texto = texto.replace("\r\n", "\n").replace("\r", "\n")
            if not texto.strip():
                self.aviso(doc, "arquivo vazio")
                continue
            m = re.match(r"^\s*(\d+)", p.stem)
            if not m:
                self.aviso(doc, "nome sem número no início: entra depois dos numerados")
            nome = re.sub(r"^\s*\d+\s*[-–—._)]*\s*", "", p.stem).strip()
            data = nome if re.fullmatch(r"\d{4}-\d{2}-\d{2}", nome) else ""
            parte = f"Parte {m.group(1)}" if m else "Parte sem número"
            rotulo = " · ".join(x for x in (parte, "" if data else nome,
                                            f"adicionada em {'/'.join(reversed(data.split('-')))}"
                                            if data else "") if x)
            exibido = renumerar(texto, numeracao, p.suffix.lower() == ".md")
            mid = materia["id"]
            doc.update({
                "pasta_abs": pasta,
                "id": f"{mid}.sint.{slug(p.stem)}",
                "tipo": "sint",
                "materia": mid,
                "materiaNome": materia["nome"],
                "pasta": rel_pasta,
                "assuntoNum": m.group(1) if m else "",
                "assuntoNome": PASTA_SINTETICO,
                "titulo": parte if data or not nome else nome,
                "rotulo": rotulo,
                "resumo_md": "",
                "status": "",
                "formato": p.suffix.lower()[1:],
                "md": exibido,
                "md_mapa": None,
                "hash": resumo_hash(texto),
            })
            self.sinteticos.append(doc)

    def carregar_questoes(self) -> None:
        """Arquivos de "Questões Turbo/": um por tema, com o mesmo nome do arquivo do tema."""
        temas = {}
        for d in self.docs_brutos:
            temas[(d["materiaNome"], posixpath.basename(d["caminho"]))] = d
        for pasta in sorted(BASE.iterdir()):
            if not pasta.is_dir() or pasta.name == CONTROLE:
                continue
            for nome_pasta, leitor, sufixo in ((PASTA_QUESTOES, ler_questoes, ""),
                                                (PASTA_QUESTOES_ME, ler_questoes_me, "_me")):
                qpasta = pasta / nome_pasta
                if not qpasta.is_dir():
                    continue
                for p in sorted(qpasta.glob("*.md")):
                    rel = p.relative_to(BASE).as_posix()
                    doc_q = {"caminho": rel}
                    tema = temas.get((pasta.name, p.name))
                    if tema is None:
                        self.aviso(doc_q, "arquivo de questões sem tema com o mesmo nome na matéria")
                        continue
                    cobertura, questoes, erros = leitor(p.read_text(encoding="utf-8"))
                    for e in erros:
                        self.aviso(doc_q, e)
                    tema.update({"arquivo_questoes" + sufixo: rel, "cobertura" + sufixo: cobertura,
                                 "questoes" + sufixo: questoes})

    def montar_questoes(self) -> list[dict]:
        """Questões de todos os temas, na ordem do material (tema, seção citada, número)."""
        saida = []
        for pos, d in enumerate(self.docs):
            if not d.get("questoes") and not d.get("questoes_me"):
                continue
            doc_q = {"caminho": d.get("arquivo_questoes") or d["arquivo_questoes_me"]}
            r = Renderizador(self, d)
            # A seção citada pode ser qualquer título do tema; o próprio título do tema (ou
            # "(início)") aponta para o texto antes da primeira seção.
            # Um subtítulo igual ao título do tema tem preferência.
            secs = {}
            for i, x in enumerate(d["titulos"]):
                secs.setdefault(chave_secao(x["t"]), (i, x["id"], x["t"]))
            for nome in (INICIO_TEMA, d["titulo"]):
                secs.setdefault(chave_secao(nome), (-1, "", d["titulo"]))
            itens = []
            for q in d.get("questoes", []):
                achada = secs.get(chave_secao(RE_NOME_BANCA.sub("", q["sec"])))
                if achada is None:
                    self.aviso(doc_q, f"Q{q['n']:03d}: seção '{q['sec']}' não existe no tema")
                    achada = (10 ** 6, "", q["sec"])
                enun = paragrafos_html(r, q["enun"])
                com = paragrafos_html(r, q["com"])
                for campo, h in (("enunciado", enun), ("comentário", com)):
                    vazou = RE_VAZOU.search(texto_de_html(h))
                    if vazou:
                        self.aviso(doc_q, f"Q{q['n']:03d}: marcação não convertida no {campo} "
                                          f"({vazou.group(0)!r})")
                itens.append(((pos, achada[0], q["n"]), {
                    "id": f"{d['id']}:Q{q['n']:03d}", "t": d["id"], "n": q["n"],
                    "d": DIFICULDADES[q["dif"]], "s": achada[2], "h": achada[1],
                    "e": enun, "g": q["gab"], "c": com}))
            # múltipla escolha: "o" = alternativas (html), "b" = estilo da banca (C ou F)
            doc_me = {"caminho": d.get("arquivo_questoes_me", doc_q["caminho"])}
            for q in d.get("questoes_me", []):
                rot = f"M{q['n']:03d}"
                achada = secs.get(chave_secao(RE_NOME_BANCA.sub("", q["sec"])))
                if achada is None:
                    self.aviso(doc_me, f"{rot}: seção '{q['sec']}' não existe no tema")
                    achada = (10 ** 6, "", q["sec"])
                enun = paragrafos_html(r, q["enun"])
                com = paragrafos_html(r, q["com"])
                ops = [r.inline(" ".join(txt.split()), False) for _, txt in q["ops"]]
                campos = [("enunciado", enun), ("comentário", com)]
                campos += [(f"alternativa {q['ops'][i][0]}", h) for i, h in enumerate(ops)]
                for campo, h in campos:
                    vazou = RE_VAZOU.search(texto_de_html(h))
                    if vazou:
                        self.aviso(doc_me, f"{rot}: marcação não convertida no {campo} "
                                           f"({vazou.group(0)!r})")
                itens.append(((pos, achada[0], 100000 + q["n"]), {
                    "id": f"{d['id']}:{rot}", "t": d["id"], "n": q["n"],
                    "d": DIFICULDADES[q["dif"]], "s": achada[2], "h": achada[1],
                    "e": enun, "g": q["gab"], "c": com, "o": ops, "b": q["banca"]}))
            saida.extend(x for _, x in sorted(itens, key=lambda y: y[0]))
        return saida

    # -- renderização e checagens
    def renderizar(self) -> dict:
        indice, pegadinhas, saida = [], [], {}
        todos = self.docs + self.controle + self.sinteticos
        n_nos = 0
        for d in todos:
            r = Renderizador(self, d)
            if d["tipo"] == "sint" and d["formato"] == "txt":
                partes = r.texto_simples(d["md"])
            else:
                partes = r.blocos(ler_blocos(d["md"].splitlines()), lista=True)
            resumo = Renderizador(self, d).inline(d["resumo_md"], False) if d["resumo_md"] else ""
            titulo = d["titulo"] if d["tipo"] == "sint" else (r.titulo or d["titulo"])
            d.update(partes=partes, toc=r.toc, titulos=r.titulos, palavras=r.palavras, resumo=resumo,
                     titulo=titulo)
            if d["md_mapa"] is not None:
                d["mapa"] = self.arvore_mapa(d, d["md_mapa"])
                ligar_mapa(d["mapa"], r)
                n_nos += contar_nos(d["mapa"])
            if d["tipo"] == "tema":
                d["partes"], d["toc"], d["ocGeral"] = ocultar_secoes(d["partes"], d["toc"])
            indice.extend(r.indice)
            if d["tipo"] == "tema":
                pegadinhas.extend(r.pegadinhas)
        self.n_nos = n_nos
        brutos = {d["id"] for d in self.sinteticos}
        for e in indice:
            vazou = RE_VAZOU.search(e[3])
            if vazou and e[0] not in brutos:
                d = next(x for x in todos if x["id"] == e[0])
                self.aviso(d, f"marcação markdown não convertida ({vazou.group(0)!r}): "
                              f"{e[3][:70]}")
        ordem = [d["id"] for d in self.docs]
        for m in self.materias:
            m["geral"] = self.paginar([d for d in self.docs if d["materia"] == m["id"]])
        # Os arquivos de _CONTROLE são conferidos (referências, markdown), mas não vão para o site:
        # a seção "Controle da base" foi ocultada a seu pedido (30/09/2026).
        indice = [e for e in indice if not e[0].startswith("controle.")]
        for d in self.docs + self.sinteticos:
            citantes = self.citado_em.get(d["id"], set())
            item = {
                "titulo": d["titulo"], "tipo": d["tipo"], "materia": d["materia"],
                "assunto": d["assuntoNome"], "num": d["assuntoNum"], "resumo": d["resumo"],
                "status": d["status"], "caminho": d["caminho"], "palavras": d["palavras"],
                "toc": d["toc"], "citadoEm": [x for x in ordem if x in citantes],
                "hash": d["hash"], "partes": d["partes"],
            }
            if "mapa" in d:
                item["mapa"] = d["mapa"]
            if "pag" in d:
                item["pag"] = d["pag"]
            if d.get("ocGeral"):
                item["ocGeral"] = d["ocGeral"]
            if d["tipo"] == "sint":
                item["rotulo"] = d["rotulo"]
                item["texto"] = d["md"]  # para copiar/baixar o resumo sintético completo
            saida[d["id"]] = item
        return {
            "meta": {"gerado": datetime.now().strftime("%d/%m/%Y %H:%M")},
            "materias": self.materias,
            "controle": dict(self.materia_por_id["controle"], temas=[]),
            "ordem": ordem,
            "docs": saida,
            "indice": indice,
            "pegadinhas": pegadinhas,
            "questoes": self.montar_questoes(),
            "fixacao": self.montar_fixacao(),
            "aulas": self.montar_aulas(),
        }

    # -- Por aula
    def montar_aulas(self) -> dict:
        """Aba "Por aula" (24/11/2026): reorganiza os temas e o resumo sintético pelas aulas do
        Estratégia. Lê `_CONTROLE/aulas-estrategia.md` (ver o próprio arquivo) e devolve
        {materia_id: [{n, t, p: [[doc, ini, fim]], s: [[doc, ini, fim]]}]}, em que ini e fim são
        posições na lista `partes` do documento (já sem as seções ocultas)."""
        arq = BASE / CONTROLE / f"{ARQUIVO_AULAS}.md"
        doc_a = {"caminho": f"{CONTROLE}/{ARQUIVO_AULAS}.md"}
        if not arq.is_file():
            return {}
        por_nome = {m["nome"]: m for m in self.materias}
        sint = {(d["materiaNome"], int(d["assuntoNum"])): d for d in self.sinteticos
                if d["assuntoNum"]}
        cobertos: dict[str, set[int]] = {}

        def norm(s: str) -> str:
            s = sem_acentos(s).lower()
            s = re.sub(r"^[\d\s.\-–—:)]+", "", s)
            return re.sub(r"[^a-z0-9]+", " ", s).strip()

        def achar(partes: list[str], ancora: str, a_partir: int = 0) -> int | None:
            alvo = norm(ancora)
            for k in range(a_partir, len(partes)):
                if norm(texto_de_html(partes[k])).startswith(alvo):
                    return k
            return None

        def faixa(d: dict, de: str | None, ate: str | None, rot: str) -> list[int] | None:
            partes = d["partes"]
            ini = 0
            if de:
                ini = achar(partes, de)
                if ini is None:
                    self.aviso(doc_a, f"{rot}: início «{de}» não encontrado em {d['caminho']}")
                    return None
            fim = len(partes)
            if ate:
                fim = achar(partes, ate, ini + 1)
                if fim is None:
                    self.aviso(doc_a, f"{rot}: fim «{ate}» não encontrado em {d['caminho']}")
                    return None
            ja = cobertos.setdefault(d["id"], set())
            if any(k in ja for k in range(ini, fim) if texto_de_html(partes[k]).strip()):
                self.aviso(doc_a, f"{rot}: trecho de {d['caminho']} já está em outra aula")
            ja.update(range(ini, fim))
            return [d["id"], ini, fim]

        saida: dict[str, list] = {}
        materia = None
        aula = None
        for linha in arq.read_text(encoding="utf-8").splitlines():
            m = re.match(r"^## (.+?)\s*$", linha)
            if m:
                materia, aula = {"nome": m.group(1), "site": None, "aulas": []}, None
                continue
            if materia is None:
                continue
            m = re.match(r"^- Disciplina no site:\s*(.+?)\s*$", linha)
            if m:
                site = por_nome.get(m.group(1))
                materia["site"] = site
                if site:
                    saida[site["id"]] = materia["aulas"]
                continue
            m = re.match(r"^### (\d{2}|Extra) - (.+?)\s*$", linha)
            if m:
                aula = {"n": m.group(1).lower(), "t": m.group(2), "p": [], "s": []}
                materia["aulas"].append(aula)
                continue
            m = re.match(r"^- (Tema|Sintético): (.+?)\s*$", linha)
            if not m or aula is None:
                continue
            tipo, resto = m.group(1), m.group(2)
            rot = f"aula {aula['n']} de {materia['nome']}"
            de = ate = None
            mm = re.search(r"\s*·\s*de «([^»]+)»(?:\s*até «([^»]+)»)?\s*$", resto)
            if mm:
                de, ate, resto = mm.group(1), mm.group(2), resto[:mm.start()]
            if materia["site"] is None:
                self.aviso(doc_a, f"{rot}: a disciplina não existe no site; item ignorado")
                continue
            if tipo == "Tema":
                caminho = resto.strip().strip("`").strip()
                d = self.por_caminho.get(caminho)
                if d is None or d["tipo"] != "tema":
                    self.aviso(doc_a, f"{rot}: tema não encontrado ({caminho})")
                    continue
                f = faixa(d, de, ate, rot)
                if f:
                    aula["p"].append(f)
            else:
                mm = re.match(r"^(.+?), parte (\d+)$", resto.strip())
                d = sint.get((mm.group(1), int(mm.group(2)))) if mm else None
                if d is None:
                    self.aviso(doc_a, f"{rot}: parte do resumo sintético não encontrada ({resto})")
                    continue
                f = faixa(d, de, ate, rot)
                if f:
                    aula["s"].append(f)

        # Conferências: todo tema e todo bloco com texto do sintético precisa estar numa aula.
        for d in self.docs:
            if d["id"] not in cobertos and d["materia"] in saida:
                self.aviso(doc_a, f"tema sem aula: {d['caminho']}")
        for d in self.sinteticos:
            if d["materia"] not in saida:  # matéria ainda sem lista de aulas
                continue
            ja = cobertos.get(d["id"], set())
            soltos = [k for k, p in enumerate(d["partes"]) if k not in ja
                      and texto_de_html(p).strip()]
            if soltos:
                self.aviso(doc_a, f"resumo sintético sem aula: {d['caminho']} (blocos "
                                  f"{soltos[0]} a {soltos[-1]})")
            elif d["id"] not in cobertos:
                self.aviso(doc_a, f"resumo sintético sem aula: {d['caminho']}")
        return saida

    # -- Fixação em detalhes
    def montar_fixacao(self) -> dict:
        """Assuntos de "<Matéria>/Feature Fixação/<assunto>/" (estrutura.md, contas.md e
        questoes.md), por matéria: {materia_id: [assunto, ...]}."""
        saida: dict[str, list] = {}
        self.n_fixacao = []
        for m in self.materias:
            raiz = BASE / m["nome"] / PASTA_FIXACAO
            if not raiz.is_dir():
                continue
            jogos = []
            for pasta in sorted(p for p in raiz.iterdir() if p.is_dir()):
                if (pasta / "jogo.md").is_file():
                    jogos.append(pasta)  # depois dos outros: liga as contas aos grupos de bp/ e dre/
                    continue
                if not (pasta / "estrutura.md").is_file():
                    continue
                assunto = carregar_fixacao(self, m, pasta)
                saida.setdefault(m["id"], []).append(assunto)
                self.n_fixacao.append((m["sigla"], assunto["titulo"], len(assunto["questoes"]),
                                       sum(1 for q in assunto["questoes"] if q["r"]),
                                       len(assunto["contas"]), len(assunto["guia"])))
            for pasta in jogos:
                jogo = carregar_jogo_classificacao(self, m, pasta, saida.get(m["id"], []))
                saida.setdefault(m["id"], []).append(jogo)
                self.n_jogos = getattr(self, "n_jogos", []) + [
                    (m["sigla"], jogo["titulo"], len(jogo["contas"]), len(jogo["cartas"]),
                     sum(1 for c in jogo["cartas"] if c["s"]), "contas" if jogo["jogo"] == "contas" else "fatos")]
        return saida

    def arvore_mapa(self, doc: dict, md: str) -> list[dict]:
        r = Renderizador(self, doc)

        def nos_da_lista(bloco: dict) -> list[dict]:
            nos = []
            for item in bloco["itens"]:
                rotulo = " ".join(b["texto"] for b in item if b["t"] == "p")
                no = {"t": r.inline(rotulo, False)}
                if RE_VAZOU.search(texto_de_html(no["t"])):
                    self.aviso(doc, f"mapa mental: marcação não convertida em '{rotulo[:60]}'")
                filhos = [f for b in item if b["t"] in ("ul", "ol") for f in nos_da_lista(b)]
                if filhos:
                    no["c"] = filhos
                nos.append(no)
            return nos

        nos = []
        for b in ler_blocos(md.splitlines()):
            if b["t"] in ("ul", "ol"):
                nos.extend(nos_da_lista(b))
            else:
                self.aviso(doc, "mapa mental: só listas com '-' são lidas; o resto foi ignorado")
        if not nos:
            self.aviso(doc, "mapa mental vazio")
        return nos

    @staticmethod
    def paginar(temas: list[dict]) -> dict:
        """Divide o resumo geral da matéria em páginas, sem quebrar blocos.

        Cada página começa num bloco; um título nunca fica sozinho no fim da página, e um tema
        que começaria no último quinto de uma página passa para a seguinte.
        """
        itens = []  # (tema, k, peso, prende_ao_proximo); k = -1 é o cabeçalho do tema
        for d in temas:
            itens.append((d["id"], -1, 200, True))
            for k, parte in enumerate(d["partes"]):
                if k in d.get("ocGeral", ()):
                    continue
                itens.append((d["id"], k, peso_parte(parte), bool(re.match(r"<h[2-6]", parte))))
        if not itens:
            return {"paginas": 0, "quebras": [], "hash": ""}
        inicios, atual = [0], 0
        for i, (_, k, peso, _) in enumerate(itens):
            cheia = atual + peso > CARACTERES_POR_PAGINA
            tema_no_fim = k == -1 and atual > 0.8 * CARACTERES_POR_PAGINA
            if atual > 0 and (cheia or tema_no_fim):
                j = i
                while j - 1 > inicios[-1] and itens[j - 1][3]:
                    j -= 1
                inicios.append(j)
                atual = sum(x[2] for x in itens[j:i])
            atual += peso
        pagina_de = []
        p = 0
        for i in range(len(itens)):
            if p < len(inicios) and i == inicios[p]:
                p += 1
            pagina_de.append(p)
        faixa: dict[str, list[int]] = {}
        for (tid, _, _, _), pg in zip(itens, pagina_de):
            faixa.setdefault(tid, [pg, pg])[1] = pg
        for d in temas:
            d["pag"] = faixa[d["id"]]
        return {
            "paginas": len(inicios),
            "quebras": [[itens[i][0], itens[i][1]] for i in inicios],
            "hash": resumo_hash("".join(d["hash"] for d in temas)),
        }


# Seções que o site não mostra nos resumos (pedido de 24/11/2026): "Pegadinhas" e "Base legal"
# saem de todas as leituras; "Relações com outros assuntos" sai só do resumo geral. Os arquivos
# não mudam (a página de Pegadinhas e as questões continuam lendo o texto completo).
RE_CABECALHO_HTML = re.compile(r'^<h([2-6]) id="([^"]+)" data-b="\d+">(.*)</h\1>$', re.S)
SECOES_FORA_DO_RESUMO = ("pegadinha", "base legal")
SECOES_FORA_DO_GERAL = ("relacoes com outros assuntos",)


def ocultar_secoes(partes: list[str], toc: list[dict]) -> tuple[list[str], list[dict], list[int]]:
    """(partes sem as seções ocultas, toc sem elas, índices das partes que só o geral esconde)."""
    saida, fora_ids, so_geral = [], set(), []
    modo = nivel = None
    for p in partes:
        m = RE_CABECALHO_HTML.match(p)
        if m:
            n = int(m.group(1))
            if modo and n <= nivel:
                modo = None
            if not modo:
                nome = sem_acentos(texto_de_html(m.group(3))).strip().lower()
                if any(x in nome for x in SECOES_FORA_DO_RESUMO):
                    modo, nivel = "fora", n
                elif any(nome.startswith(x) for x in SECOES_FORA_DO_GERAL):
                    modo, nivel = "geral", n
            if modo == "fora":
                fora_ids.add(m.group(2))
        if modo == "fora":
            continue
        if modo == "geral":
            so_geral.append(len(saida))
        saida.append(p)
    return saida, [x for x in toc if x["id"] not in fora_ids], so_geral


def contar_nos(nos: list[dict]) -> int:
    return sum(1 + contar_nos(n.get("c", [])) for n in nos)


# ----------------------------------------------------------------------------- edição pelo site
#
# O editor do site recebe o arquivo em HTML simples (html_editor), o administrador edita e o
# navegador devolve o HTML. montar_md volta ao Markdown: os blocos que não mudaram voltam ao
# arquivo exatamente como estavam; só os alterados são escritos de novo, no estilo da base
# (listas com "-" e recuo de 2 espaços, tabelas "| a | b |", um parágrafo por linha). Cada trecho
# escrito é relido e comparado com o que foi editado, e nada é gravado se alguma palavra ou
# imagem se perder na conversão.

class ErroEdicao(Exception):
    """Edição que não pode ser gravada sem perder informação (a mensagem vai para o site)."""


VAZIOS = {"br", "img", "hr", "col", "wbr", "input", "meta", "link", "source", "area", "base"}
IGNORADOS = {"script", "style", "template", "head", "title", "noscript", "svg", "math",
             "button", "select", "textarea", "iframe", "object"}
BLOCOS_HTML = {"p", "div", "h1", "h2", "h3", "h4", "h5", "h6", "ul", "ol", "li", "blockquote",
               "table", "thead", "tbody", "tfoot", "tr", "td", "th", "caption", "colgroup", "pre",
               "hr", "section", "article", "header", "footer", "figure", "figcaption", "main",
               "aside", "nav", "address", "dl", "dt", "dd", "details", "summary", "center"}
TITULOS_HTML = {"h1", "h2", "h3", "h4", "h5", "h6"}


class No:
    """Elemento (tag, atributos, filhos) ou trecho de texto (tag None) de uma árvore HTML."""
    __slots__ = ("tag", "attrs", "filhos", "texto")

    def __init__(self, tag: str | None = None, attrs=None, texto: str = ""):
        self.tag, self.attrs, self.filhos, self.texto = tag, dict(attrs or {}), [], texto


class LeitorHtml(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.raiz = No("raiz")
        self.pilha = [self.raiz]
        self.ignorar = 0

    def handle_starttag(self, tag, attrs):
        if self.ignorar or tag in IGNORADOS:
            self.ignorar += tag not in VAZIOS
            return
        no = No(tag, [(k, v or "") for k, v in attrs])
        self.pilha[-1].filhos.append(no)
        if tag not in VAZIOS:
            self.pilha.append(no)

    def handle_startendtag(self, tag, attrs):
        if not self.ignorar and tag not in IGNORADOS:
            self.pilha[-1].filhos.append(No(tag, [(k, v or "") for k, v in attrs]))

    def handle_endtag(self, tag):
        if self.ignorar:
            self.ignorar -= tag not in VAZIOS
            return
        for k in range(len(self.pilha) - 1, 0, -1):
            if self.pilha[k].tag == tag:
                del self.pilha[k:]
                break

    def handle_data(self, data):
        if not self.ignorar:
            self.pilha[-1].filhos.append(No(None, texto=data))


def ler_html(h: str) -> No:
    leitor = LeitorHtml()
    leitor.feed(h)
    leitor.close()
    return leitor.raiz


def texto_no(no: No) -> str:
    if no.tag is None:
        return no.texto
    if no.tag == "br":
        return "\n"
    return "".join(texto_no(f) for f in no.filhos)


def elementos(no: No, tag: str, dentro_de: str | None = None):
    """Elementos `tag` abaixo de `no`, sem entrar em elementos `dentro_de` (ex.: tabela interna)."""
    for f in no.filhos:
        if f.tag == tag:
            yield f
        if f.tag is not None and f.tag != dentro_de:
            yield from elementos(f, tag, dentro_de)


def estilo(no: No, prop: str) -> str:
    for parte in no.attrs.get("style", "").split(";"):
        k, _, v = parte.partition(":")
        if k.strip().lower() == prop:
            return v.strip().lower()
    return ""


def largura_pct(no: No) -> float | None:
    m = re.fullmatch(r"(\d+(?:\.\d+)?)%", estilo(no, "width") or no.attrs.get("width", "").strip())
    return float(m.group(1)) if m and float(m.group(1)) > 0 else None


def alinhamento(no: No) -> str | None:
    a = estilo(no, "text-align") or no.attrs.get("align", "").lower()
    return a if a in ("center", "right") else None


def canonico(no: No) -> str:
    """Forma do bloco que importa para o Markdown (tags, texto e poucos atributos)."""
    if no.tag is None:
        return html.escape(no.texto, quote=False)
    extra = ""
    if no.tag == "ol":
        extra = no.attrs.get("start", "")
    elif no.tag == "pre":
        extra = no.attrs.get("data-lang", "")
    elif no.tag in ("th", "td"):
        extra = alinhamento(no) or ""
    elif no.tag == "img":
        extra = f'{no.attrs.get("data-arquivo", "")}|{largura_pct(no) or ""}'
    elif no.tag == "col":
        extra = str(largura_pct(no) or "")
    elif no.tag == "table":
        extra = no.attrs.get("data-filtros", "")
    return f"<{no.tag} {extra}>" + "".join(canonico(f) for f in no.filhos) + f"</{no.tag}>"


def unidades(nos: list[No]) -> list[No]:
    """Blocos de um contêiner: cada elemento de bloco é um; trechos soltos seguidos (texto,
    negrito, imagem...) formam um parágrafo. Contêineres genéricos (div com blocos, section...)
    são abertos."""
    saida, soltos = [], []

    def fechar():
        if any(n.tag is not None or n.texto.strip() for n in soltos):
            p = No("p")
            p.filhos = list(soltos)
            saida.append(p)
        soltos.clear()

    for no in nos:
        if no.tag is None or no.tag not in BLOCOS_HTML:
            soltos.append(no)
            continue
        fechar()
        t = no.tag
        if t in ("p", "dt", "dd", "summary", "figcaption", "caption", "address"):
            if any(f.tag in BLOCOS_HTML for f in no.filhos):
                saida.extend(unidades(no.filhos))
            else:
                p = No("p")
                p.filhos = no.filhos
                saida.append(p)
        elif t in ("div", "section", "article", "header", "footer", "figure", "main", "aside",
                   "nav", "dl", "details", "center"):
            if any(f.tag in BLOCOS_HTML for f in no.filhos):
                saida.extend(unidades(no.filhos))
            else:
                p = No("p")
                p.filhos = no.filhos
                saida.append(p)
        elif t == "li":
            lista = No("ul")
            lista.filhos = [no]
            saida.append(lista)
        elif t in ("thead", "tbody", "tfoot", "tr", "td", "th", "colgroup"):
            saida.extend(unidades(no.filhos))
        else:
            saida.append(no)
    fechar()
    return saida


# -- trechos de uma linha: ("t", texto, marcas), ("c", código, marcas), ("br",) e
# ("img", arquivo, alt, largura). As marcas são "b" (negrito), "i" (itálico) e "u" (sublinhado).

def corridas(nos: list[No], marcas: frozenset = frozenset()) -> list[tuple]:
    saida: list[tuple] = []
    for no in nos:
        t = no.tag
        if t is None:
            saida.append(("t", no.texto, marcas))
            continue
        if t == "br":
            saida.append(("br",))
            continue
        if t == "img":
            if no.attrs.get("data-arquivo"):
                largura = largura_pct(no)
                saida.append(("img", no.attrs["data-arquivo"], no.attrs.get("alt", ""),
                              int(round(largura)) if largura else None))
            continue
        if t in ("code", "kbd", "samp", "tt"):
            saida.append(("c", texto_no(no), marcas))
            continue
        novas = set(marcas)
        if t in ("b", "strong"):
            novas.add("b")
        elif t in ("i", "em", "cite", "dfn", "var"):
            novas.add("i")
        elif t in ("u", "ins"):
            novas.add("u")
        peso = estilo(no, "font-weight")
        if peso in ("bold", "bolder") or (peso.isdigit() and int(peso) >= 600):
            novas.add("b")
        elif peso in ("normal", "lighter") or (peso.isdigit() and int(peso) < 600):
            novas.discard("b")
        if estilo(no, "font-style") == "italic":
            novas.add("i")
        elif estilo(no, "font-style") == "normal":
            novas.discard("i")
        if "underline" in estilo(no, "text-decoration") + estilo(no, "text-decoration-line"):
            novas.add("u")
        bloco = t in BLOCOS_HTML
        if bloco and saida and saida[-1][0] != "br":
            saida.append(("br",))
        saida.extend(corridas(no.filhos, frozenset(novas)))
        if bloco:
            saida.append(("br",))
    return saida


def normalizar(cs: list[tuple]) -> list[tuple]:
    """Forma comparável dos trechos: espaços simples, marcas sem espaço nas pontas, trechos
    vizinhos iguais juntos, sem quebras de linha no começo ou no fim."""
    soltos: list[tuple] = []
    for c in cs:
        if c[0] in ("t", "c"):
            texto = re.sub(r"[​﻿]", "", c[1])
            texto = re.sub(r"[\s   ]+", " ", texto)
            if c[0] == "c":
                texto = texto.strip()
                if texto:
                    soltos.append(("c", texto, c[2]))
                continue
            miolo = texto.strip(" ")
            if not miolo:
                if texto:
                    soltos.append(("t", " ", frozenset()))
                continue
            if texto[0] == " ":
                soltos.append(("t", " ", frozenset()))
            soltos.append(("t", miolo, c[2]))
            if texto[-1] == " ":
                soltos.append(("t", " ", frozenset()))
        else:
            soltos.append(c)
    saida: list[tuple] = []
    for c in soltos:
        anterior = saida[-1] if saida else None
        if c[0] == "t" and c[1] == " ":
            if anterior is None or anterior[0] == "br" or (anterior[0] == "t" and anterior[1].endswith(" ")):
                continue
        if c[0] == "br" and anterior and anterior[0] == "t" and anterior[1].endswith(" "):
            texto = anterior[1][:-1]
            saida.pop()
            if texto:
                saida.append(("t", texto, anterior[2]))
            anterior = saida[-1] if saida else None
        if c[0] == "t" and anterior and anterior[0] == "t" and anterior[2] == c[2]:
            saida[-1] = ("t", anterior[1] + c[1], c[2])
            continue
        saida.append(c)
    while saida and (saida[-1][0] == "br" or (saida[-1][0] == "t" and saida[-1][1] == " ")):
        saida.pop()
    if saida and saida[-1][0] == "t" and saida[-1][1].endswith(" "):
        saida[-1] = ("t", saida[-1][1].rstrip(" "), saida[-1][2])
    while saida and saida[0][0] == "br":
        saida.pop(0)
    return saida


def encosta(cs: list[tuple], k: int) -> bool:
    """O trecho k encosta, sem espaço, numa letra, num número, num * ou em outro trecho marcado?"""
    for j, lado in ((k - 1, -1), (k + 1, 0)):
        if 0 <= j < len(cs) and cs[j][0] == "t" and (cs[j][2] or re.match(r"[\w*]", cs[j][1][lado])):
            return True
    return False


def escapar_md(texto: str) -> str:
    texto = re.sub(r"([\\*`<])", r"\\\1", texto)
    return texto.replace("![", "\\![")


class Escritor:
    """Escreve em Markdown os blocos alterados no editor, conferindo cada trecho."""

    def __init__(self, r: Renderizador):
        self.r = r

    # -- trechos de uma linha
    def inline(self, nos: list[No], contexto: str = "p") -> str:
        cs = normalizar(corridas(nos))
        if contexto == "h":  # título é uma linha só: quebras viram espaço
            cs = normalizar([("t", " ", frozenset()) if c[0] == "br" else c for c in cs])
        if not cs:
            return ""
        # Da forma mais limpa para a mais segura: marcas ** e * com o texto como está; <b>/<i>
        # só onde o negrito ou o itálico encosta numa letra ou em outra marca; o mesmo com "\"
        # antes de * ` e <; e, por fim, <b>/<i> em tudo.
        for tags, seguro in (("nao", False), ("misto", False), ("misto", True), ("sim", True)):
            md = self.escrever(cs, tags, seguro)
            if contexto == "cel":
                md = md.replace("|", "\\|")
            elif contexto in ("p", "li"):
                md = proteger_inicio(md)
            if self.confere(md, cs, contexto):
                return md
        trecho = texto_de_html("".join(c[1] for c in cs if c[0] in ("t", "c")))[:80]
        raise ErroEdicao(f"não consegui converter este trecho sem mudar a formatação: “{trecho}”")

    @staticmethod
    def escrever(cs: list[tuple], tags: str, seguro: bool) -> str:
        partes = []
        for k, c in enumerate(cs):
            if c[0] == "br":
                partes.append("<br>")
                continue
            if c[0] == "img":
                alt = re.sub(r"[\]\n]", " ", c[2]).strip()
                partes.append(f"![{alt}]({c[1]})" + (f"{{largura={c[3]}%}}" if c[3] else ""))
                continue
            texto, marcas = c[1], c[2]
            if c[0] == "c":
                if seguro:
                    miolo = f"`{escapar_md(texto)}`"
                else:
                    cerca = "`" * (max((len(x) for x in re.findall(r"`+", texto)), default=0) + 1)
                    espaco = " " if texto.startswith("`") or texto.endswith("`") else ""
                    miolo = f"{cerca}{espaco}{texto}{espaco}{cerca}"
            else:
                miolo = escapar_md(texto) if seguro else texto
            if texto.strip() and ("b" in marcas or "i" in marcas):
                if tags == "sim" or (tags == "misto" and encosta(cs, k)):
                    if "i" in marcas:
                        miolo = f"<i>{miolo}</i>"
                    if "b" in marcas:
                        miolo = f"<b>{miolo}</b>"
                else:
                    m = "***" if {"b", "i"} <= marcas else "**" if "b" in marcas else "*"
                    miolo = f"{m}{miolo}{m}"
            if texto.strip() and "u" in marcas:
                miolo = f"<u>{miolo}</u>"
            partes.append(miolo)
        return "".join(partes)

    def confere(self, md: str, cs: list[tuple], contexto: str) -> bool:
        """Relê o Markdown escrito e confere se volta aos mesmos trechos."""
        if contexto == "cel":
            celulas = dividir_linha("| " + md + " |")
            if len(celulas) != 1:
                return False
            md = celulas[0]
        elif contexto == "h":
            m = RE_TITULO.match("# " + md)
            if not m:
                return False
            md = m.group(2)
        else:
            blocos = ler_blocos([md])
            if len(blocos) != 1 or blocos[0]["t"] != "p":
                return False
            md = blocos[0]["texto"]
        relido = normalizar(corridas(ler_html(self.r.inline(md, False, editor=True)).filhos))
        return relido == cs

    # -- blocos
    def blocos(self, nos: list[No]) -> list[str]:
        return [md for md in (self.bloco(u) for u in unidades(nos)) if md.strip()]

    def bloco(self, no: No) -> str:
        t = no.tag
        if t in TITULOS_HTML:
            texto = self.inline(no.filhos, "h")
            return f"{'#' * int(t[1])} {texto}" if texto else ""
        if t in ("ul", "ol"):
            return "\n".join(self.lista(no, ""))
        if t == "blockquote":
            dentro = "\n\n".join(self.blocos(no.filhos))
            return "\n".join(f"> {x}" if x else ">" for x in dentro.split("\n")) if dentro else ""
        if t == "table":
            return self.tabela(no)
        if t == "pre":
            texto = texto_no(no).strip("\n")
            if not texto.strip():
                return ""
            cerca = "```"
            while cerca in texto:
                cerca += "`"
            return f"{cerca}{no.attrs.get('data-lang', '')}\n{texto}\n{cerca}"
        if t == "hr":
            return "---"
        return self.inline(no.filhos, "p")

    def lista(self, no: No, recuo_atual: str) -> list[str]:
        ordenada = no.tag == "ol"
        try:
            n = int(no.attrs.get("start") or 1)
        except ValueError:
            n = 1
        itens: list[list] = []  # [li, listas internas soltas logo depois dele]
        for f in no.filhos:
            if f.tag == "li":
                itens.append([f, []])
            elif f.tag in ("ul", "ol"):  # lista dentro da lista, fora de um item (Chrome faz isso)
                if not itens:
                    itens.append([No("li"), []])
                itens[-1][1].append(f)
            elif f.tag is not None or f.texto.strip():
                li = No("li")
                li.filhos = [f]
                itens.append([li, []])
        linhas: list[str] = []
        for li, internas in itens:
            filhos = li.filhos + internas
            k = 0
            while k < len(filhos) and (filhos[k].tag is None or filhos[k].tag not in BLOCOS_HTML):
                k += 1
            primeira = self.inline(filhos[:k], "li")
            resto = unidades(filhos[k:])
            if not primeira and resto and resto[0].tag == "p":
                primeira, resto = self.inline(resto[0].filhos, "li"), resto[1:]
            marcador = f"{n}." if ordenada else "-"
            dentro = recuo_atual + " " * (len(marcador) + 1)
            corpo: list[str] = []
            for u in resto:
                if u.tag in ("ul", "ol"):
                    corpo.extend(self.lista(u, dentro))
                    continue
                md = self.bloco(u)
                if md.strip():
                    corpo.append("")
                    corpo.extend(dentro + x if x else "" for x in md.split("\n"))
            if not primeira and not corpo:
                continue
            linhas.append(f"{recuo_atual}{marcador} {primeira}")
            linhas.extend(corpo)
            n += 1
        return linhas

    def tabela(self, no: No) -> str:
        linhas = []
        for tr in elementos(no, "tr", "table"):
            celulas = []
            for c in tr.filhos:
                if c.tag in ("td", "th"):
                    celulas.append((self.inline(c.filhos, "cel"), alinhamento(c)))
                    try:
                        extra = int(c.attrs.get("colspan") or 1) - 1
                    except ValueError:
                        extra = 0
                    celulas.extend([("", None)] * max(0, min(extra, 50)))
            if celulas:
                linhas.append(celulas)
        if not linhas:
            return ""
        ncol = max(len(x) for x in linhas)
        linhas = [x + [("", None)] * (ncol - len(x)) for x in linhas]
        marca = {"center": ":---:", "right": "---:", None: "---"}
        md = ["| " + " | ".join(c[0] for c in x) + " |" for x in linhas]
        md.insert(1, "|" + "|".join(marca[c[1]] for c in linhas[0]) + "|")
        cols = [largura_pct(c) for c in elementos(no, "col", "table")]
        if len(cols) == ncol and all(cols):
            md.insert(0, f"<!-- colunas: {' '.join(num_curto(x) for x in cols)} -->")
        if no.attrs.get("data-filtros", "").strip():
            md.insert(0, f"<!-- filtros: {no.attrs['data-filtros'].strip()} -->")
        legenda = " ".join(self.inline(c.filhos, "p") for c in elementos(no, "caption", "table"))
        return (legenda + "\n\n" if legenda.strip() else "") + "\n".join(md)


def proteger_inicio(md: str) -> str:
    """Parágrafo que começaria um bloco ("1. ", "- ", "# ", "> ", "|"...) ganha uma barra."""
    if not inicia_bloco(md):
        return md
    m = re.match(r"\s*(\d{1,9})([.)])", md)
    if m:
        return m.group(1) + "\\" + md[m.end(1):]
    s = md.lstrip()
    return "\\" + s if s[:1] in "#>|-*+`_<" else md


def html_bloco_editor(b: dict, r: Renderizador) -> str:
    """HTML simples de um bloco, para o editor do site (o inverso de Escritor.bloco)."""
    t = b["t"]
    linha = functools.partial(r.inline, registrar=False, editor=True)
    if t == "h":
        return f'<h{b["nivel"]}>{linha(b["texto"])}</h{b["nivel"]}>'
    if t == "p":
        return f"<p>{linha(b['texto'])}</p>"
    if t in ("ul", "ol"):
        inicio = f' start="{b["inicio"]}"' if t == "ol" and b["inicio"] not in (None, 1) else ""
        itens = []
        for item in b["itens"]:
            partes = [linha(x["texto"]) if k == 0 and x["t"] == "p" else html_bloco_editor(x, r)
                      for k, x in enumerate(item)]
            itens.append("<li>" + "".join(partes) + "</li>")
        return f"<{t}{inicio}>{''.join(itens)}</{t}>"
    if t == "citacao":
        return "<blockquote>" + "".join(html_bloco_editor(x, r) for x in b["blocos"]) + "</blockquote>"
    if t == "tabela":
        ncol = max([len(b["cab"])] + [len(x) for x in b["linhas"]])
        alin = b["alin"] + [None] * (ncol - len(b["alin"]))
        _, colunas = colunas_html(b, ncol)

        def celula(tag: str, md: str, k: int) -> str:
            st = f' style="text-align:{alin[k]}"' if alin[k] else ""
            return f"<{tag}{st}>{linha(md)}</{tag}>"

        def tr(tag: str, cels: list[str]) -> str:
            return "<tr>" + "".join(celula(tag, c, k) for k, c in
                                    enumerate(cels + [""] * (ncol - len(cels)))) + "</tr>"

        corpo = "".join(tr("td", x) for x in b["linhas"])
        filtros = f' data-filtros="{esc(", ".join(b["filtros"]))}"' if b.get("filtros") else ""
        return (f"<table{filtros}>{colunas}<thead>{tr('th', b['cab'])}</thead>"
                f"<tbody>{corpo}</tbody></table>")
    if t == "codigo":
        lang = f' data-lang="{esc(b["lang"])}"' if b.get("lang") else ""
        return f'<pre{lang}><code>{html.escape(b["texto"], quote=False)}</code></pre>'
    return "<hr>"


def renderizador_editor(caminho: Path) -> Renderizador:
    tipo = "sint" if caminho.parent.name == PASTA_SINTETICO else "tema"
    doc = {"id": "", "tipo": tipo, "caminho": caminho.relative_to(BASE).as_posix(),
           "pasta_abs": caminho.parent}
    return Renderizador(Base(), doc)


def html_editor(texto: str, caminho: Path, numerar: bool = False) -> str:
    """HTML do arquivo para o editor. Com numerar=True, cada bloco leva data-o="k": o navegador
    devolve os blocos que continuam iguais como <hr data-o-igual="k">, e eles voltam ao arquivo
    exatamente como eram (ver `montar_md`)."""
    r = renderizador_editor(caminho)
    partes = [html_bloco_editor(b, r) for b in ler_blocos(texto.split("\n"))]
    if numerar:
        partes = [re.sub(r"^<(\w+)", rf'<\1 data-o="{k}"', h, count=1) for k, h in enumerate(partes)]
    return "".join(partes)


def texto_separado(no: No) -> str:
    """Texto com espaço entre blocos (para não juntar a última palavra de um à primeira do outro)."""
    if no.tag is None:
        return no.texto
    miolo = "".join(texto_separado(f) for f in no.filhos)
    return f" {miolo} " if no.tag in BLOCOS_HTML or no.tag == "br" else miolo


def palavras_e_imagens(raiz: No) -> tuple[list[str], list[str]]:
    return (re.findall(r"\w+", texto_separado(raiz)),
            [i.attrs.get("data-arquivo", "") for i in elementos(raiz, "img")
             if i.attrs.get("data-arquivo")])


def montar_md(original: str, raiz: No, caminho: Path) -> str:
    """Markdown do arquivo editado: blocos iguais aos do original voltam como eram no arquivo."""
    linhas = original.split("\n")
    blocos = ler_blocos(linhas)
    r = renderizador_editor(caminho)
    originais = [ler_html(html_bloco_editor(b, r)).filhos[0] for b in blocos]
    antes = [canonico(o) for o in originais]
    # Blocos que o navegador marcou como intactos (<hr data-o-igual="k">) voltam como eram.
    novos: list[No] = []
    iguais: dict[int, int] = {}
    for u in unidades(raiz.filhos):
        k = u.attrs.get("data-o-igual", "") if u.tag == "hr" else ""
        if k.isdigit() and int(k) < len(blocos):
            iguais[len(novos)] = int(k)
            novos.append(originais[int(k)])
        else:
            novos.append(u)
    raiz = No("raiz")
    raiz.filhos = novos
    # Os outros são comparados pela forma; só os diferentes são escritos de novo.
    livres = [i for i in range(len(novos)) if i not in iguais]
    usados = set(iguais.values())
    candidatos = [k for k in range(len(blocos)) if k not in usados]
    comparador = difflib.SequenceMatcher(None, [canonico(novos[i]) for i in livres],
                                         [antes[k] for k in candidatos], autojunk=False)
    for a, b, tamanho in comparador.get_matching_blocks():
        for k in range(tamanho):
            iguais[livres[a + k]] = candidatos[b + k]
    escritor = Escritor(r)
    pedacos: list[tuple[str, int | None]] = []
    for i, u in enumerate(novos):
        if i in iguais:
            b = blocos[iguais[i]]
            pedacos.append(("\n".join(linhas[b["l0"]:b["l1"]]), iguais[i]))
        else:
            md = escritor.bloco(u)
            if md.strip():
                pedacos.append((md, None))
    saida = ""
    for j, (md, k) in enumerate(pedacos):
        if j:
            ka = pedacos[j - 1][1]
            if k is not None and ka is not None and k == ka + 1:
                entre = linhas[blocos[ka]["l1"]:blocos[k]["l0"]]
                saida += "\n" + "".join(x + "\n" for x in entre)
            else:
                saida += "\n\n"
        saida += md
    saida = saida.rstrip("\n") + "\n"
    enviado = palavras_e_imagens(raiz)
    gravado = palavras_e_imagens(ler_html(html_editor(saida, caminho)))
    if enviado != gravado:
        for k, (x, y) in enumerate(zip(enviado[0] + [""], gravado[0] + [""])):
            if x != y:
                perto = " ".join(enviado[0][max(0, k - 6):k + 6])
                raise ErroEdicao(f"a conversão mudaria o texto perto de “{perto}”; nada foi gravado")
        raise ErroEdicao("a conversão perderia uma imagem; nada foi gravado")
    return saida


def localizar_doc(doc_id: str) -> Path | None:
    """Arquivo de um tema ou de uma parte do resumo sintético, pelo id usado no site."""
    for pasta in sorted(BASE.iterdir()):
        mid = slug(pasta.name)
        if not pasta.is_dir() or pasta.name == CONTROLE or not doc_id.startswith(mid + "."):
            continue
        for p in sorted(pasta.rglob("*.md")):
            partes = p.relative_to(pasta).parts
            if not set(PASTAS_ESPECIAIS) & set(partes) and f"{mid}.{slug(p.stem)}" == doc_id:
                return p
        sint = pasta / PASTA_SINTETICO
        if sint.is_dir():
            for p in sint.iterdir():
                if (p.is_file() and p.suffix.lower() in (".md", ".txt")
                        and not p.name.upper().startswith("LEIA-ME")
                        and f"{mid}.sint.{slug(p.stem)}" == doc_id):
                    return p
    return None


def versao_de(dados: bytes) -> str:
    return hashlib.sha1(dados).hexdigest()[:16]


def decodificar(dados: bytes) -> str:
    try:
        texto = dados.decode("utf-8-sig")
    except UnicodeDecodeError:
        texto = dados.decode("cp1252", errors="replace")
    return texto.replace("\r\n", "\n").replace("\r", "\n")


def nomear_imagens_novas(raiz: No, caminho: Path) -> list[tuple[str, bytes]]:
    """Dá nome às imagens coladas no editor ("<arquivo> - imagem N.ext", ao lado do arquivo)."""
    usados = set()
    for p in caminho.parent.iterdir():
        m = re.match(re.escape(caminho.stem) + r" - imagem (\d+)\.", p.name)
        if m:
            usados.add(int(m.group(1)))
    novas, k = [], 0
    for img in elementos(raiz, "img"):
        if img.attrs.get("data-arquivo"):
            continue
        m = re.match(r"data:image/(png|jpe?g|gif|webp);base64,(.+)$", img.attrs.get("src", ""), re.S)
        if not m:
            continue  # imagem de fora (link da internet): não dá para guardar
        k += 1
        while k in usados:
            k += 1
        extensao = ".jpg" if m.group(1).startswith("jp") else "." + m.group(1)
        arquivo = f"{caminho.stem} - imagem {k}{extensao}"
        img.attrs["data-arquivo"] = arquivo
        img.attrs.setdefault("alt", "imagem")
        novas.append((arquivo, base64.b64decode(m.group(2))))
    return novas


def guardar_anterior(caminho: Path, dados: bytes) -> Path:
    """Cópia do arquivo antes da edição, em edicoes-anteriores/ (fora do git), com data e hora."""
    rel = caminho.relative_to(BASE)
    destino = (EDICOES_ANTERIORES / rel.parent /
               f"{caminho.stem} ({datetime.now():%Y-%m-%d %H-%M-%S}){caminho.suffix}")
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_bytes(dados)
    return destino


def senha_confere(usuario: str, senha: str) -> bool:
    iteracoes, sal, esperado = ADMIN_SENHA
    obtido = hashlib.pbkdf2_hmac("sha256", senha.encode("utf-8"), bytes.fromhex(sal), iteracoes)
    return hmac.compare_digest(obtido.hex(), esperado) and usuario.strip().upper() == ADMIN_USUARIO


def assinatura_sessao(validade: str) -> str:
    chave = hashlib.sha256(b"estudos-sessao:" + bytes.fromhex(ADMIN_SENHA[2])).digest()
    return hmac.new(chave, validade.encode("ascii"), hashlib.sha256).hexdigest()


def nova_sessao() -> str:
    validade = str(int(time.time()) + SESSAO_DIAS * 86400)
    return f"{validade}.{assinatura_sessao(validade)}"


def sessao_valida(sessao: str | None) -> bool:
    validade, _, assinatura = (sessao or "").partition(".")
    return (validade.isdigit() and int(validade) > time.time()
            and hmac.compare_digest(assinatura_sessao(validade), assinatura))


# ----------------------------------------------------------------------------- saída

DESCRICAO = ("Missão Fiscal, base de estudos para Auditor Fiscal: resumos por matéria e por tópico, mapas "
             "mentais, busca em todo o material, pegadinhas e questões de Certo ou Errado.")
# Ícone da aba: um livro com as abas coloridas das quatro primeiras matérias.
ICONE_SVG = (
    "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'>"
    "<rect x='20' y='4' width='10' height='5' rx='1.5' fill='#0b7285'/>"
    "<rect x='20' y='10' width='10' height='5' rx='1.5' fill='#b45309'/>"
    "<rect x='20' y='16' width='10' height='5' rx='1.5' fill='#3f4fc4'/>"
    "<rect x='20' y='22' width='10' height='5' rx='1.5' fill='#a3174f'/>"
    "<rect x='2' y='2' width='22' height='28' rx='3.5' fill='#2b3f7a'/>"
    "<rect x='7' y='9' width='12' height='2.5' rx='1.25' fill='#fff'/>"
    "<rect x='7' y='14.5' width='9' height='2.5' rx='1.25' fill='#fff' fill-opacity='.65'/>"
    "</svg>"
)


def ler_conta() -> dict | None:
    """Configuração do login com Google: {"cliente": ID do cliente OAuth, "api": URL da Data API}."""
    cfg: dict = {}
    if CONTA_JSON.exists():
        try:
            lido = json.loads(CONTA_JSON.read_text(encoding="utf-8"))
            if isinstance(lido, dict):
                cfg = lido
        except (OSError, ValueError):
            print(f"AVISO: {CONTA_JSON.name} não é um JSON válido; o login com Google fica desligado.")
    cliente = (os.environ.get("ESTUDOS_GOOGLE_CLIENT_ID") or cfg.get("cliente") or "").strip()
    api = (os.environ.get("ESTUDOS_NEON_API") or cfg.get("api") or "").strip().rstrip("/")
    if not cliente and not api:
        return None
    if not cliente.endswith(".apps.googleusercontent.com") or not api.startswith("https://"):
        print("AVISO: a configuração da conta está incompleta (cliente Google terminado em "
              ".apps.googleusercontent.com e URL https da Data API); o login fica desligado.")
        return None
    if not api.endswith("/rest/v1"):
        api += "/rest/v1"
    return {"cliente": cliente, "api": api}


ESQUELETO_PRIVADO = (
    '<!DOCTYPE html>\n<html lang="pt-BR"><head><meta charset="utf-8">'
    '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
    '<meta name="claude:search" content="Missão Fiscal: caderno de estudos em português para '
    'concursos, com resumos por disciplina, mapas mentais, questões de Certo ou Errado e de '
    'múltipla escolha e jogos de contabilidade. Tem busca, marca-texto e tema claro ou escuro.">'
    '<style>:root{color-scheme:light;box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);'
    'padding-bottom:env(safe-area-inset-bottom,0px)}html{scroll-padding-top:env(safe-area-inset-top,0px)}'
    'body{margin:0;padding:0}img{max-width:100%}[hidden]:not([hidden=until-found i]){display:none!important}'
    '</style></head><body>\n')


def montar_paginas(dados: dict) -> tuple[str, str, str]:
    """Devolve (página do site, HTML da página privada e o dados.js que vai ao lado dele)."""
    modelo = MODELO.read_text(encoding="utf-8")
    if MARCADOR_DADOS not in modelo:
        raise SystemExit(f"O modelo {MODELO.name} não contém o marcador {MARCADOR_DADOS}.")
    dados = dict(dados, conta=ler_conta())
    bruto = json.dumps(dados, ensure_ascii=False, separators=(",", ":"))
    bruto = bruto.replace("</", "<\\/").replace("<!--", "<\\!--")
    pagina = modelo.replace(MARCADOR_DADOS, bruto)
    icone = "data:image/svg+xml," + (ICONE_SVG.replace("#", "%23")
                                     .replace("<", "%3C").replace(">", "%3E"))
    site = ('<!doctype html>\n<html lang="pt-BR">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, '
            'viewport-fit=cover">\n'
            f'<meta name="description" content="{esc(DESCRICAO)}">\n'
            '<meta name="robots" content="noindex, nofollow">\n'
            f'<link rel="icon" href="{icone}">\n' + pagina + "\n</html>\n")
    vazia = modelo.replace(MARCADOR_DADOS + "</script>", '</script>\n<script src="dados.js"></script>')
    if vazia == modelo:
        raise SystemExit(f"O modelo {MODELO.name} não fecha o script logo após o marcador.")
    privada = ESQUELETO_PRIVADO + vazia + "\n</body></html>\n"
    return site, privada, "window.__DADOS=" + bruto + ";\n"


def escrever(caminho: Path, texto: str) -> None:
    caminho.parent.mkdir(parents=True, exist_ok=True)
    # open() em vez de write_text(newline=...), que só existe a partir do Python 3.10
    with open(caminho, "w", encoding="utf-8", newline="\n") as f:
        f.write(texto)


def gerar(escrever_saida: bool = True) -> tuple["Base", dict, int]:
    """Carrega a base, monta os dados e, se pedido, grava as duas saídas (devolve o tamanho)."""
    base = Base()
    base.carregar()
    dados = base.renderizar()
    tamanho = 0
    if escrever_saida:
        site, pagina_privada, dados_privada = montar_paginas(dados)
        escrever(SAIDA_SITE, site)
        escrever(SAIDA_PAGINA_PRIVADA, pagina_privada)
        escrever(SAIDA_DADOS_PRIVADA, dados_privada)
        tamanho = len(site.encode("utf-8"))
    return base, dados, tamanho


TRAVA_GERACAO = threading.Lock()


# ----------------------------------------------------------------------------- rascunhos
#
# A página "Escrever" grava cada resumo próprio em ENTRADA/ como um .html simples:
#   ENTRADA/AAAA-MM-DD - <Matéria> - <título>.html
# com <meta name="materia">, <meta name="data"> e <title>, e o texto no <body>, com a formatação
# que o editor dá (tamanho, cor, realce e alinhamento em style="..."). As imagens ficam ao lado,
# "<nome do arquivo> - imagem N.ext", e o <img src> aponta para elas: o arquivo abre em qualquer
# navegador. No "processe a entrada" o .html e as imagens dele são lidos juntos e vão juntos para
# ENTRADA/processados/.

def _meta(h: str, nome: str) -> str:
    m = re.search(rf'<meta name="{nome}" content="([^"]*)"', h)
    return html.unescape(m.group(1)) if m else ""


def rascunho_caminho(arq: object) -> Path | None:
    """Rascunho pelo nome do arquivo: só .html direto em ENTRADA/ (sem pastas nem "..")."""
    if not isinstance(arq, str) or not arq.lower().endswith(".html") or arq != Path(arq).name:
        return None
    if arq.startswith(".") or any(c in arq for c in '\\/:*?"<>|'):
        return None
    caminho = ENTRADA / arq
    return caminho if caminho.is_file() else None


def ler_rascunho(caminho: Path) -> dict:
    dados = caminho.read_bytes()
    h = dados.decode("utf-8", errors="replace")
    m = re.search(r"<body[^>]*>(.*)</body>", h, re.S)
    corpo = m.group(1).strip() if m else h
    titulo = re.search(r"<title>(.*?)</title>", h, re.S)

    def embutir(m: re.Match) -> str:  # imagem ao lado -> data: (o editor não lê arquivos)
        tag, src = m.group(0), html.unescape(m.group(2))
        arquivo = ENTRADA / src
        if src != Path(src).name or not arquivo.is_file():
            return tag
        tipo = TIPOS_IMAGEM.get(arquivo.suffix.lower(), "image/png")
        dados_img = base64.b64encode(arquivo.read_bytes()).decode("ascii")
        return (tag.replace(m.group(1), f'src="data:{tipo};base64,{dados_img}" '
                                        f'data-arquivo="{esc(src)}"', 1))

    corpo = re.sub(r'<img\b[^>]*?(src="([^"]*)")[^>]*>', embutir, corpo)
    return {"arq": caminho.name, "versao": versao_de(dados), "html": corpo,
            "titulo": html.unescape(titulo.group(1).strip()) if titulo else caminho.stem,
            "materia": _meta(h, "materia"), "data": _meta(h, "data"),
            "alterado": datetime.fromtimestamp(caminho.stat().st_mtime).isoformat(timespec="seconds")}


def listar_rascunhos() -> list[dict]:
    if not ENTRADA.is_dir():
        return []
    saida = []
    for p in sorted(ENTRADA.glob("*.html")):
        r = ler_rascunho(p)
        r["palavras"] = len(re.findall(r"\w+", texto_de_html(r.pop("html"))))
        saida.append(r)
    return saida


def documento_rascunho(corpo: str, titulo: str, materia: str, data_estudo: str) -> str:
    return ("<!DOCTYPE html>\n<html lang=\"pt-BR\">\n<head>\n<meta charset=\"utf-8\">\n"
            f"<title>{esc(titulo)}</title>\n<meta name=\"materia\" content=\"{esc(materia)}\">\n"
            f"<meta name=\"data\" content=\"{esc(data_estudo)}\">\n"
            "<meta name=\"origem\" content=\"Missão Fiscal · Escrever\">\n"
            "<style>body{font-family:Arial,sans-serif;max-width:21cm;margin:2cm auto;line-height:1.5}"
            "img{max-width:100%}table{border-collapse:collapse}td,th{border:1px solid #999;"
            "padding:4px 8px}</style>\n</head>\n<body>\n" + corpo.strip() + "\n</body>\n</html>\n")


def novo_rascunho(materia: str, data_estudo: str, titulo: str) -> Path:
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", data_estudo or ""):
        data_estudo = date.today().isoformat()
    limpo = lambda s: re.sub(r"\s+", " ", re.sub(r'[\\/:*?"<>|\x00-\x1f]', " ", s)).strip(" .")
    titulo = re.sub(r"\s+", " ", titulo).strip()[:120] or "Resumo"
    base_nome = f"{data_estudo} - {limpo(materia)[:60] or 'Matéria'} - {limpo(titulo)[:80] or 'Resumo'}"
    ENTRADA.mkdir(exist_ok=True)
    caminho, n = ENTRADA / f"{base_nome}.html", 1
    while caminho.exists():
        n += 1
        caminho = ENTRADA / f"{base_nome} ({n}).html"
    caminho.write_text(documento_rascunho("<p><br></p>", titulo, materia, data_estudo),
                       encoding="utf-8", newline="\n")
    return caminho


def salvar_rascunho(caminho: Path, corpo: str, titulo: str | None = None) -> dict:
    """Grava o texto do editor: imagens novas (data:) viram arquivos ao lado; as que já eram
    arquivos voltam a apontar para eles; imagens que saíram do texto são apagadas."""
    atual = ler_rascunho(caminho)
    stem = caminho.stem
    usados = {int(m.group(1)) for p in ENTRADA.iterdir()
              for m in [re.match(re.escape(stem) + r" - imagem (\d+)\.", p.name)] if m}
    proximo = [max(usados, default=0)]
    novos: list[tuple[str, bytes]] = []
    nomes_tmp: dict[str, str] = {}  # data-tmp do editor -> arquivo criado (o editor passa a usá-lo)

    def trocar(m: re.Match) -> str:
        tag = m.group(0)
        tmp = re.search(r'data-tmp="([^"]*)"', tag)
        arq = re.search(r'data-arquivo="([^"]*)"', tag)
        src = re.search(r'src="([^"]*)"', tag)
        if arq and Path(html.unescape(arq.group(1))).name.startswith(stem + " - imagem "):
            nome = html.unescape(arq.group(1))
        else:
            d = re.match(r"data:image/(png|jpe?g|gif|webp);base64,(.+)$",
                         html.unescape(src.group(1)) if src else "", re.S)
            if not d:
                return tag  # imagem de fora: fica o endereço
            proximo[0] += 1
            extensao = ".jpg" if d.group(1).startswith("jp") else "." + d.group(1)
            nome = f"{stem} - imagem {proximo[0]}{extensao}"
            novos.append((nome, base64.b64decode(d.group(2))))
            if tmp:
                nomes_tmp[tmp.group(1)] = nome
        tag = re.sub(r'\s*data-(?:arquivo|tmp)="[^"]*"', "", tag)
        novo_src = f'src="{esc(nome)}"'
        return tag.replace(src.group(0), novo_src, 1) if src else tag.replace("<img", f"<img {novo_src}", 1)

    corpo = re.sub(r"<img\b[^>]*>", trocar, corpo)
    for nome, dados in novos:
        (ENTRADA / nome).write_bytes(dados)
    em_uso = {html.unescape(s) for s in re.findall(r'<img\b[^>]*?src="([^"]*)"', corpo)}
    for p in ENTRADA.iterdir():
        if p.name.startswith(stem + " - imagem ") and p.name not in em_uso:
            p.unlink()
    caminho.write_text(documento_rascunho(corpo, titulo or atual["titulo"], atual["materia"],
                                          atual["data"]), encoding="utf-8", newline="\n")
    return nomes_tmp


def descartar_rascunho(caminho: Path) -> Path:
    """Tira o rascunho (e as imagens dele) de ENTRADA/, guardando em edicoes-anteriores/."""
    destino = EDICOES_ANTERIORES / "rascunhos-descartados" / f"{datetime.now():%Y-%m-%d %H-%M-%S}"
    destino.mkdir(parents=True, exist_ok=True)
    for p in list(ENTRADA.iterdir()):
        if p == caminho or p.name.startswith(caminho.stem + " - imagem "):
            p.replace(destino / p.name)
    return destino


class Manipulador(http.server.SimpleHTTPRequestHandler):
    """Serve a pasta site/ sem cache, recebe as novas partes do resumo sintético e as edições.

    Os pedidos só são aceitos da própria página em localhost (Host e Origin conferidos,
    cabeçalho X-Estudos obrigatório): outro site aberto no navegador não consegue gravar nada.
    Abrir e salvar uma edição exige ainda a sessão do administrador (X-Estudos-Sessao), obtida
    em /__estudos/entrar com usuário e senha.
    """

    def end_headers(self) -> None:
        self.send_header("Cache-Control", "no-cache")
        super().end_headers()

    def responder(self, codigo: int, dados: dict) -> None:
        corpo = json.dumps(dados, ensure_ascii=False).encode("utf-8")
        self.send_response(codigo)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def da_propria_pagina(self) -> bool:
        porta = self.server.server_address[1]
        hosts = {f"localhost:{porta}", f"127.0.0.1:{porta}"}
        origem = self.headers.get("Origin")
        return (self.headers.get("Host") in hosts and self.headers.get("X-Estudos") == "1"
                and (origem is None or origem in {f"http://{h}" for h in hosts}))

    def administrador(self) -> bool:
        return self.da_propria_pagina() and sessao_valida(self.headers.get("X-Estudos-Sessao"))

    def do_GET(self) -> None:
        url = urlsplit(self.path)
        if url.path in (ROTA_RASCUNHOS, ROTA_RASCUNHO):
            if not self.administrador():
                self.responder(401, {"ok": False, "erro": "entre como administrador"})
            elif url.path == ROTA_RASCUNHOS:
                self.responder(200, {"ok": True, "rascunhos": listar_rascunhos()})
            else:
                caminho = rascunho_caminho((parse_qs(url.query).get("arq") or [""])[0])
                if caminho is None:
                    self.responder(404, {"ok": False, "erro": "rascunho não encontrado"})
                else:
                    self.responder(200, {"ok": True, **ler_rascunho(caminho)})
            return
        if url.path in (ROTA_SINTETICO, ROTA_SESSAO, ROTA_FONTE):
            if not self.da_propria_pagina():
                self.responder(403, {"ok": False, "erro": "pedido recusado"})
            elif url.path == ROTA_SINTETICO:
                self.responder(200, {"ok": True})
            elif not self.administrador():
                self.responder(401, {"ok": False, "erro": "entre como administrador"})
            elif url.path == ROTA_SESSAO:
                self.responder(200, {"ok": True})
            else:
                self.abrir_fonte((parse_qs(url.query).get("id") or [""])[0])
            return
        super().do_GET()

    def ler_pedido(self) -> dict | None:
        """Corpo JSON do pedido (ou None, já respondido com o erro)."""
        tamanho = int(self.headers.get("Content-Length") or 0)
        if not 0 < tamanho <= LIMITE_SINTETICO:
            self.responder(413, {"ok": False, "erro": "texto vazio ou grande demais"})
            return None
        try:
            pedido = json.loads(self.rfile.read(tamanho).decode("utf-8"))
        except ValueError:
            pedido = None
        if not isinstance(pedido, dict):
            self.responder(400, {"ok": False, "erro": "pedido inválido"})
            return None
        return pedido

    def do_POST(self) -> None:
        rota = urlsplit(self.path).path
        if rota in (ROTA_RASCUNHO, ROTA_RASCUNHO_NOVO, ROTA_RASCUNHO_DESCARTAR,
                    ROTA_ORTOGRAFIA, ROTA_ORTOGRAFIA_ADICIONAR):
            if not self.administrador():
                self.responder(401, {"ok": False, "erro": "a sessão expirou; entre de novo"})
            elif rota in (ROTA_ORTOGRAFIA, ROTA_ORTOGRAFIA_ADICIONAR):
                self.ortografia(rota)
            else:
                self.rascunho(rota)
            return
        if rota not in (ROTA_SINTETICO, ROTA_ENTRAR, ROTA_SALVAR, ROTA_RELATO):
            self.responder(404, {"ok": False, "erro": "endereço desconhecido"})
            return
        if not self.da_propria_pagina():
            self.responder(403, {"ok": False, "erro": "pedido recusado"})
            return
        if rota == ROTA_ENTRAR:
            self.entrar()
        elif rota == ROTA_RELATO:
            self.receber_relato()
        elif rota == ROTA_SALVAR:
            if not self.administrador():
                self.responder(401, {"ok": False, "erro": "a sessão expirou; entre de novo"})
                return
            self.salvar_edicao()
        else:
            self.receber_sintetico()

    def rascunho(self, rota: str) -> None:
        pedido = self.ler_pedido()
        if pedido is None:
            return
        with TRAVA_GERACAO:
            if rota == ROTA_RASCUNHO_NOVO:
                materia, titulo = pedido.get("materia"), pedido.get("titulo", "")
                if not (isinstance(materia, str) and materia.strip() and isinstance(titulo, str)):
                    self.responder(400, {"ok": False, "erro": "escolha a matéria"})
                    return
                caminho = novo_rascunho(materia, str(pedido.get("data") or ""), titulo)
                print(f"Escrever: rascunho novo em ENTRADA/{caminho.name}", flush=True)
                self.responder(200, {"ok": True, **ler_rascunho(caminho)})
                return
            caminho = rascunho_caminho(pedido.get("arq"))
            if caminho is None:
                self.responder(404, {"ok": False, "erro": "rascunho não encontrado (já processado?)"})
                return
            if rota == ROTA_RASCUNHO_DESCARTAR:
                destino = descartar_rascunho(caminho)
                print(f"Escrever: rascunho descartado ({destino.relative_to(RAIZ).as_posix()})", flush=True)
                self.responder(200, {"ok": True})
                return
            corpo, titulo = pedido.get("html"), pedido.get("titulo")
            if not isinstance(corpo, str) or (titulo is not None and not isinstance(titulo, str)):
                self.responder(400, {"ok": False, "erro": "pedido inválido"})
                return
            if pedido.get("versao") != versao_de(caminho.read_bytes()):
                self.responder(409, {"ok": False, "erro": "o rascunho mudou em outra aba; "
                                     "recarregue a página"})
                return
            nomes = salvar_rascunho(caminho, corpo, (titulo or "").strip() or None)
            self.responder(200, {"ok": True, "versao": versao_de(caminho.read_bytes()),
                                 "imagens": nomes})

    def ortografia(self, rota: str) -> None:
        """Escrever: {palavras: [...]} -> as erradas; {sugerir: "palavra"} -> as sugestões;
        em ROTA_ORTOGRAFIA_ADICIONAR, {palavra} vai para o dicionário pessoal."""
        pedido = self.ler_pedido()
        if pedido is None:
            return
        import ortografia  # só o servidor usa (sistema/ortografia.py)
        if not ortografia.disponivel():
            self.responder(503, {"ok": False, "erro": "dicionário não encontrado em sistema/dicionario"})
            return
        verificador = ortografia.verificador()
        if rota == ROTA_ORTOGRAFIA_ADICIONAR:
            palavra = pedido.get("palavra")
            if not (isinstance(palavra, str) and verificador.adicionar(palavra)):
                self.responder(400, {"ok": False, "erro": "palavra inválida"})
                return
            print(f"Ortografia: \"{palavra.strip()}\" entrou no dicionário pessoal", flush=True)
            self.responder(200, {"ok": True})
            return
        if isinstance(pedido.get("sugerir"), str):
            self.responder(200, {"ok": True, "sugestoes": verificador.sugerir(pedido["sugerir"])})
            return
        palavras = pedido.get("palavras")
        if not (isinstance(palavras, list) and len(palavras) <= 20000
                and all(isinstance(x, str) for x in palavras)):
            self.responder(400, {"ok": False, "erro": "pedido inválido"})
            return
        self.responder(200, {"ok": True, "erradas": [x for x in dict.fromkeys(palavras)
                                                     if not verificador.certa(x)]})

    def receber_relato(self) -> None:
        pedido = self.ler_pedido()
        if pedido is None:
            return
        qid, motivo = pedido.get("id"), pedido.get("motivo")
        if not (isinstance(qid, str) and isinstance(motivo, str) and motivo.strip()
                and len(motivo) <= 4000):
            self.responder(400, {"ok": False, "erro": "relato vazio ou grande demais"})
            return
        try:
            with TRAVA_GERACAO:
                onde = gravar_relato(qid, motivo)
        except ValueError as erro:
            self.responder(400, {"ok": False, "erro": str(erro)})
            return
        print(f"Questão reportada: {onde} (ENTRADA/{RELATOS.name})", flush=True)
        self.responder(200, {"ok": True})

    def entrar(self) -> None:
        pedido = self.ler_pedido()
        if pedido is None:
            return
        usuario, senha = pedido.get("usuario"), pedido.get("senha")
        if not (isinstance(usuario, str) and isinstance(senha, str) and senha_confere(usuario, senha)):
            time.sleep(1)  # atrasa tentativas seguidas
            self.responder(401, {"ok": False, "erro": "usuário ou senha incorretos"})
            return
        print("Administrador: entrou no site.", flush=True)
        self.responder(200, {"ok": True, "sessao": nova_sessao(), "dias": SESSAO_DIAS})

    def abrir_fonte(self, doc_id: str) -> None:
        caminho = localizar_doc(doc_id) if doc_id else None
        if caminho is None:
            self.responder(404, {"ok": False, "erro": "arquivo não encontrado"})
            return
        dados = caminho.read_bytes()
        texto = decodificar(dados)
        resposta = {"ok": True, "versao": versao_de(dados), "formato": caminho.suffix.lower()[1:],
                    "arquivo": caminho.relative_to(BASE).as_posix()}
        if caminho.suffix.lower() == ".txt":
            resposta["texto"] = texto
        else:
            resposta["html"] = html_editor(texto, caminho, numerar=True)
        self.responder(200, resposta)

    def salvar_edicao(self) -> None:
        pedido = self.ler_pedido()
        if pedido is None:
            return
        doc_id = pedido.get("id")
        caminho = localizar_doc(doc_id) if isinstance(doc_id, str) and doc_id else None
        if caminho is None:
            self.responder(404, {"ok": False, "erro": "arquivo não encontrado"})
            return
        rel = caminho.relative_to(BASE).as_posix()
        txt = caminho.suffix.lower() == ".txt"
        conteudo = pedido.get("texto" if txt else "html")
        if not isinstance(conteudo, str):
            self.responder(400, {"ok": False, "erro": "pedido inválido"})
            return
        with TRAVA_GERACAO:
            dados = caminho.read_bytes()
            if pedido.get("versao") != versao_de(dados):
                self.responder(409, {"ok": False, "erro": "o arquivo mudou desde que o editor foi "
                                     "aberto (em outra aba ou fora do site); copie o que editou, "
                                     "recarregue a página e edite de novo"})
                return
            original = decodificar(dados)
            imagens: list[tuple[str, bytes]] = []
            if txt:
                novo = conteudo.replace("\r\n", "\n").replace("\r", "\n")
            else:
                try:
                    raiz = ler_html(conteudo)
                    imagens = nomear_imagens_novas(raiz, caminho)
                    novo = montar_md(original, raiz, caminho)
                except ErroEdicao as erro:
                    self.responder(422, {"ok": False, "erro": str(erro)})
                    return
            if not novo.strip():
                self.responder(422, {"ok": False, "erro": "o texto ficaria vazio; nada foi gravado"})
                return
            if novo == original:
                self.responder(200, {"ok": True, "arquivo": rel, "semMudanca": True, "avisos": []})
                return
            copia = guardar_anterior(caminho, dados)
            for arquivo, bytes_imagem in imagens:
                (caminho.parent / arquivo).write_bytes(bytes_imagem)
            saida = novo.replace("\n", "\r\n") if b"\r\n" in dados else novo
            prefixo = b"\xef\xbb\xbf" if dados.startswith(b"\xef\xbb\xbf") else b""
            caminho.write_bytes(prefixo + saida.encode("utf-8"))
            print(f"Edição do administrador: ESTUDOS/{rel} (versão anterior em "
                  f"{copia.relative_to(RAIZ).as_posix()})", flush=True)
            try:
                base, _, _ = gerar()
            except Exception as erro:  # o arquivo já está salvo; só a geração falhou
                self.responder(500, {"ok": False, "arquivo": rel,
                                     "erro": f"edição salva, mas o site não foi gerado: {erro}"})
                return
        avisos = [a[len(rel) + 2:] for a in base.avisos if a.startswith(rel + ":")]
        self.responder(200, {"ok": True, "arquivo": rel, "avisos": avisos,
                             "imagens": [a for a, _ in imagens]})

    def receber_sintetico(self) -> None:
        pedido = self.ler_pedido()
        if pedido is None:
            return
        try:
            materia, texto = pedido["materia"], pedido.get("texto", "")
            docx = base64.b64decode(pedido["docx"]) if pedido.get("docx") else b""
        except (ValueError, KeyError, TypeError, AttributeError):
            self.responder(400, {"ok": False, "erro": "pedido inválido"})
            return
        pasta = pastas_das_materias().get(materia) if isinstance(materia, str) else None
        if pasta is None or not isinstance(texto, str) or not (texto.strip() or docx):
            self.responder(400, {"ok": False, "erro": "disciplina desconhecida ou texto vazio"})
            return
        if docx:
            try:
                blocos, _ = docx_para_blocos(docx)
            except Exception:
                blocos = []
            if not any(md.strip() for md, _ in blocos):
                self.responder(400, {"ok": False, "erro": "não consegui ler o arquivo .docx"})
                return
        with TRAVA_GERACAO:
            caminho = salvar_sintetico(pasta, texto, docx)
            rel = caminho.relative_to(BASE).as_posix()
            print(f"Resumo sintético: parte salva em ESTUDOS/{rel}", flush=True)
            try:
                base, _, _ = gerar()
            except Exception as erro:  # o arquivo já está salvo; só a geração falhou
                self.responder(500, {"ok": False, "arquivo": rel,
                                     "erro": f"parte salva, mas o site não foi gerado: {erro}"})
                return
        avisos = [a for a in base.avisos if a.startswith(f"{pasta.name}/{PASTA_SINTETICO}/")]
        self.responder(200, {"ok": True, "arquivo": rel, "id": f"{materia}.sint.{slug(caminho.stem)}",
                             "avisos": avisos})


class ServidorLocal(http.server.ThreadingHTTPServer):
    allow_reuse_address = False  # no Windows, True deixaria dois servidores na mesma porta


def servir(porta: int, abrir: bool = False) -> int:
    manipulador = functools.partial(Manipulador, directory=str(PASTA_SITE))
    servidor = None
    for tentativa in range(porta, porta + 50):  # porta ocupada: tenta a seguinte
        try:
            servidor = ServidorLocal(("127.0.0.1", tentativa), manipulador)
            break
        except OSError:
            continue
    if servidor is None:
        print(f"\nNenhuma porta livre entre {porta} e {porta + 49}.")
        return 1
    porta = servidor.server_address[1]
    print(f"\nSite no ar em http://localhost:{porta}/ (Ctrl+C ou feche a janela para parar)", flush=True)
    import ortografia  # o dicionário do Escrever carrega em segundo plano (cerca de 2 s)
    threading.Thread(target=ortografia.aquecer, daemon=True).start()
    if abrir:
        import webbrowser
        webbrowser.open(f"http://localhost:{porta}/")
    with servidor:
        try:
            servidor.serve_forever()
        except KeyboardInterrupt:
            print("\nServidor parado.")
    return 0


def main(argv: list[str]) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    if not BASE.is_dir():
        print(f"Pasta não encontrada: {BASE}")
        return 1
    if "--questoes-pendentes" in argv or "--cobrir" in argv:
        base = Base()
        base.carregar()
        i = argv.index("--questoes-pendentes" if "--questoes-pendentes" in argv else "--cobrir")
        args = [a for a in argv[i + 1:] + argv[:i] if not a.startswith("--")]
        if "--cobrir" in argv:
            for msg in cobrir(base, args):
                print(msg)
        else:
            print(questoes_pendentes(base, args[0] if args else "", me="--me" in argv))
        return 0
    if "--importar-html" in argv:
        i = argv.index("--importar-html")
        origem = ""
        if "--origem" in argv:
            j = argv.index("--origem")
            origem = argv[j + 1] if j + 1 < len(argv) else ""
            argv = argv[:j] + argv[j + 2:]
            i = argv.index("--importar-html")
        args = [a for a in argv[i + 1:] if not a.startswith("--")]
        if len(args) != 2:
            print('Uso: python sistema/gerar.py --importar-html "<Matéria>" <arquivo.html> '
                  '[--origem "<endereço | título>"]')
            return 1
        try:
            caminho = importar_html(args[0], Path(args[1]), origem)
        except (ErroEdicao, OSError) as erro:
            print(f"Nada importado: {erro}")
            return 1
        print(f"Parte salva em ESTUDOS/{caminho.relative_to(BASE).as_posix()}")
        argv = [a for a in argv if a not in ("--importar-html", *args)]
    verificar = "--verificar" in argv
    base, dados, tamanho = gerar(escrever_saida=not verificar)
    n_temas, n_ctrl = len(base.docs), len(base.controle)
    tipos = {}
    for p in dados["pegadinhas"]:
        tipos[p["v"] or "obs"] = tipos.get(p["v"] or "obs", 0) + 1
    print(f"Base {base.versao} ({base.data}): {len(base.materias)} matérias, {n_temas} temas "
          f"e {n_ctrl} arquivos de controle")
    print(f"Índice de busca: {len(dados['indice'])} trechos · Pegadinhas: "
          f"{len(dados['pegadinhas'])} (E {tipos.get('E', 0)}, C {tipos.get('C', 0)}, "
          f"observações {tipos.get('obs', 0)})")
    com_mapa = sum(1 for d in base.docs if d.get("mapa"))
    print(f"Mapas mentais: {com_mapa} de {n_temas} temas ({base.n_nos} ramos) · "
          f"Resumo sintético: {len(base.sinteticos)} arquivo(s)")
    por_materia, por_materia_me = {}, {}
    for q in dados["questoes"]:
        alvo_q = por_materia_me if "o" in q else por_materia
        alvo_q[q["t"].split(".")[0]] = alvo_q.get(q["t"].split(".")[0], 0) + 1
    print(f"Questões turbo: {sum(por_materia.values())} (" + " · ".join(
        f"{m['sigla']} {por_materia.get(m['id'], 0)}" for m in base.materias) + ")")
    print(f"Múltipla escolha: {sum(por_materia_me.values())} (" + " · ".join(
        f"{m['sigla']} {por_materia_me.get(m['id'], 0)}" for m in base.materias) + ")")
    print("Resumo geral: " + " · ".join(
        f"{m['sigla']} {m['geral']['paginas']} págs." for m in base.materias))
    for sig, tit, nq, nr, nc, ng in getattr(base, "n_fixacao", []):
        print(f"Fixação: {sig} · {tit} · {nq} questões ({nr} com resolução) · {nc} contas"
              + (f" · guia com {ng} questões-modelo" if ng else ""))
    for sig, tit, nc, nk, nh, nome in getattr(base, "n_jogos", []):
        print(f"Fixação: {sig} · {tit} · {nc} {nome} · {nk} cartas ({nh} com história)")
    if not verificar:
        print(f"Gerado: {SAIDA_SITE.relative_to(RAIZ).as_posix()} ({tamanho // 1024} KB) e "
              f"{SAIDA_PAGINA_PRIVADA.relative_to(RAIZ).as_posix()}")
    if base.avisos:
        print(f"\n{len(base.avisos)} aviso(s):")
        for a in base.avisos:
            print("  -", a)
    else:
        print("Nenhum aviso: todas as referências resolvem e não sobrou markdown sem conversão.")
    if "--servir" in argv and not verificar:
        return servir(PORTA_LOCAL, "--abrir" in argv)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
