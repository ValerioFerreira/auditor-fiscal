"""Verificação ortográfica da página Escrever (só com `python sistema/gerar.py --servir`).

Dicionário: VERO 3.3.0 (português do Brasil, Acordo de 1990), o mesmo do LibreOffice, em
sistema/dicionario/ (LGPLv3 e MPL; créditos em README_pt_BR.txt). Está no formato do Hunspell:
o .dic traz os radicais com as marcas das regras de prefixo e sufixo do .aff; a palavra está
certa se ela mesma, ou o radical que sobra depois de tirar um prefixo e/ou um sufixo permitidos
para ele, está no .dic. Valem também:
- o dicionário pessoal (sistema/dicionario/pessoal.dic, uma palavra por linha), que recebe o
  "Adicionar ao dicionário" do site;
- o vocabulário dos temas da base: palavras que o dicionário não tem, mas aparecem pelo menos
  duas vezes nos temas (termos técnicos, latinismos, nomes de leis).

Sugestões, na ideia do Hunspell (sem a busca por n-gramas): maiúscula, tabela REP do .aff
(erros comuns, como "cao" por "ção"), acentos e cedilha (MAP), as edições de uma letra (falta,
sobra, troca, inversão) e a separação em duas palavras; se faltar sugestão, duas edições, com
tempo limitado. A ordem favorece a diferença só de acento, a tecla vizinha e as palavras mais
usadas na base.
"""
from __future__ import annotations

import math
import re
import threading
import time
import unicodedata
from collections import Counter
from pathlib import Path

PASTA = Path(__file__).resolve().parent / "dicionario"
AFF, DIC = PASTA / "pt_BR.aff", PASTA / "pt_BR.dic"
PESSOAL = PASTA / "pessoal.dic"
BASE = Path(__file__).resolve().parent.parent / "ESTUDOS"
# pastas da matéria que não são temas (o vocabulário aceito vem só dos temas, que são revisados)
FORA_DOS_TEMAS = {"Resumo Sintético", "Questões Turbo", "Questões Múltipla Escolha",
                  "Feature Fixação", "_CONTROLE"}
MINIMO_NA_BASE = 2  # vezes que a palavra precisa aparecer nos temas para valer como certa
RE_PALAVRA = re.compile(r"[^\W\d_]+(?:['’-][^\W\d_]+)*")
RE_MD_FORA = re.compile(r"`[^`\n]*`|<!--.*?-->|<[^>\n]+>|\]\([^)\n]*\)|https?://\S+", re.S)
RE_MD_ENFASE = re.compile(r"\*+|(?<![^\W_])_+|_+(?![^\W_])")
# teclado ABNT2: a troca por uma tecla vizinha é o erro de digitação mais comum
LINHAS_TECLADO = ("qwertyuiop", "asdfghjklç", "zxcvbnm")
MAX_PALAVRA = 60


def _vizinhas() -> dict[str, set[str]]:
    pos = {c: (i, j) for i, linha in enumerate(LINHAS_TECLADO) for j, c in enumerate(linha)}
    viz: dict[str, set[str]] = {c: set() for c in pos}
    for a, (i, j) in pos.items():
        for b, (k, m) in pos.items():
            if a != b and abs(i - k) <= 1 and abs(j - m) <= 1:
                viz[a].add(b)
    return viz


VIZINHAS = _vizinhas()


def sem_acento(s: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def _condicao(cond: str, sufixo: bool):
    """Condição do .aff ('.', 'ar', '[^aeiou]o') -> (tamanho, regex) ou None se sempre vale."""
    if cond == ".":
        return None
    partes, i = [], 0
    while i < len(cond):
        c = cond[i]
        if c == "[":
            fim = cond.index("]", i + 1)
            miolo = cond[i + 1:fim]
            neg = miolo.startswith("^")
            miolo = miolo[1:] if neg else miolo
            partes.append("[" + ("^" if neg else "") + "".join(re.escape(x) for x in miolo) + "]")
            i = fim + 1
        else:
            partes.append("." if c == "." else re.escape(c))
            i += 1
    return len(partes), re.compile("".join(partes) + (r"\Z" if sufixo else ""))


def _confere(cond, raiz: str, sufixo: bool) -> bool:
    if cond is None:
        return True
    n, rx = cond
    if len(raiz) < n:
        return False
    return rx.match(raiz, len(raiz) - n) is not None if sufixo else rx.match(raiz) is not None


class Verificador:
    def __init__(self) -> None:
        self.flags: dict[str, str] = {}  # radical -> marcas das regras que ele aceita
        self.proibidas: set[str] = set()
        self.nao_sugerir_flag = ""
        self.proibida_flag = ""
        self.sufixos: dict[str, list] = {}  # o que o sufixo acrescenta -> regras
        self.prefixos: dict[str, list] = {}
        self.max_suf = self.max_pre = 0
        self.rep: list[tuple[str, str]] = []
        self.mapa: dict[str, str] = {}  # letra -> outras formas dela (acento, cedilha)
        self.tentar = ""
        self.quebras: list[str] = []
        self.pessoal: set[str] = set()
        self.da_base: set[str] = set()
        self.frequencia: Counter = Counter()
        self.cache: dict[str, bool] = {}
        self.trava = threading.Lock()

    # ---------- carga ----------
    def carregar(self) -> None:
        self._ler_aff()
        self._ler_dic()
        self._ler_pessoal()
        self._ler_base()

    def _ler_aff(self) -> None:
        linhas = AFF.read_text(encoding="utf-8-sig").splitlines()
        cabecalhos: dict[tuple[str, str], bool] = {}
        for linha in linhas:
            f = linha.split()
            if not f or f[0].startswith("#"):
                continue
            chave = f[0]
            if chave in ("SFX", "PFX") and len(f) == 4 and f[3].isdigit():
                cabecalhos[(chave, f[1])] = f[2] == "Y"
            elif chave in ("SFX", "PFX") and len(f) >= 5:
                flag, tira, poe, cond = f[1], f[2], f[3], f[4]
                if "/" in poe:  # sufixo com continuação: só as siglas dos estados usam; ficam de fora
                    continue
                tira = "" if tira == "0" else tira
                poe = "" if poe == "0" else poe
                sufixo = chave == "SFX"
                # agrupadas pelo que acrescentam e pelo que tiram: a raiz se procura uma vez por
                # grupo, e só as regras das marcas dela são conferidas
                destino = self.sufixos if sufixo else self.prefixos
                (destino.setdefault(poe, {}).setdefault(tira, {}).setdefault(flag, [])
                 .append((cabecalhos.get((chave, flag), False), _condicao(cond, sufixo))))
                if sufixo:
                    self.max_suf = max(self.max_suf, len(poe))
                else:
                    self.max_pre = max(self.max_pre, len(poe))
            elif chave == "REP" and len(f) == 3:
                self.rep.append((f[1].replace("_", " "), f[2].replace("_", " ")))
            elif chave == "MAP" and len(f) == 2 and not f[1].isdigit():
                grupo = [c for c in f[1] if c.islower()]
                for c in grupo:
                    self.mapa[c] = "".join(x for x in grupo if x != c)
            elif chave == "TRY" and len(f) == 2:
                self.tentar = "".join(dict.fromkeys(c for c in f[1] if c.islower()))
            elif chave == "BREAK" and len(f) == 2 and not f[1].isdigit():
                self.quebras.append(f[1])
            elif chave == "NOSUGGEST" and len(f) == 2:
                self.nao_sugerir_flag = f[1]
            elif chave == "FORBIDDENWORD" and len(f) == 2:
                self.proibida_flag = f[1]

    def _ler_dic(self) -> None:
        linhas = DIC.read_text(encoding="utf-8-sig").splitlines()
        for linha in linhas[1:]:
            linha = linha.strip()
            if not linha or " " in linha or "\t" in linha:  # expressões com espaço ficam de fora
                continue
            palavra, _, marcas = linha.partition("/")
            if self.proibida_flag and self.proibida_flag in marcas:
                self.proibidas.add(palavra)
                continue
            self.flags[palavra] = self.flags.get(palavra, "") + marcas

    def _ler_pessoal(self) -> None:
        if PESSOAL.is_file():
            for linha in PESSOAL.read_text(encoding="utf-8-sig").splitlines():
                linha = unicodedata.normalize("NFC", linha.strip())
                if linha and not linha.startswith("#"):
                    self.pessoal.add(linha)

    @staticmethod
    def _palavras_do_md(texto: str) -> list[str]:
        """Palavras do texto de um .md, sem caminhos, endereços, marcas e pedaços de palavra."""
        texto = RE_MD_FORA.sub(" ", texto)  # `caminho`, comentários, etiquetas, ](endereço)
        texto = RE_MD_ENFASE.sub("", texto)  # **A**dministração -> Administração
        saida = []
        for m in RE_PALAVRA.finditer(texto):
            p = m.group()
            antes = texto[m.start() - 1] if m.start() else " "
            if antes in "-–/#.@" or any(c.isupper() for c in p[1:]):  # -ção (sufixo), siglas
                continue
            saida.append(p)
        return saida

    def _ler_base(self) -> None:
        nos_temas: Counter = Counter()
        if BASE.is_dir():
            for arq in BASE.rglob("*.md"):
                try:
                    texto = unicodedata.normalize("NFC", arq.read_text(encoding="utf-8-sig"))
                except (OSError, UnicodeDecodeError):
                    continue
                palavras = self._palavras_do_md(texto)
                self.frequencia.update(p.lower() for p in palavras)
                rel = arq.relative_to(BASE).parts
                if len(rel) >= 3 and not FORA_DOS_TEMAS.intersection(rel):
                    nos_temas.update(palavras)
        self.da_base = {p for p, n in nos_temas.items()
                        if n >= MINIMO_NA_BASE and len(p) > 2 and not self._certa(p)}

    # ---------- conferência ----------
    def _sufixo(self, p: str, exige: str = "", sugerindo: bool = False) -> bool:
        """p = radical + sufixo? `exige`: marca de prefixo que o radical também precisa ter."""
        n = len(p)
        for k in range(max(1, n - self.max_suf), n + 1):
            grupos = self.sufixos.get(p[k:])
            if not grupos:
                continue
            inicio = p[:k]
            for tira, por_flag in grupos.items():
                raiz = inicio + tira
                marcas = self.flags.get(raiz)
                if marcas is None or (exige and exige not in marcas):
                    continue
                if sugerindo and self.nao_sugerir_flag and self.nao_sugerir_flag in marcas:
                    continue
                for flag in marcas:
                    for cruza, cond in por_flag.get(flag, ()):
                        if (cruza or not exige) and _confere(cond, raiz, True):
                            return True
        return False

    def _prefixo(self, p: str, sugerindo: bool = False) -> bool:
        for k in range(0, min(len(p) - 1, self.max_pre) + 1):
            grupos = self.prefixos.get(p[:k])
            if not grupos:
                continue
            resto = p[k:]
            for tira, por_flag in grupos.items():
                raiz = tira + resto
                marcas = self.flags.get(raiz)
                pode = marcas is not None and not (
                    sugerindo and self.nao_sugerir_flag and self.nao_sugerir_flag in marcas)
                for flag, regras in por_flag.items():
                    for cruza, cond in regras:
                        if not _confere(cond, raiz, False):
                            continue
                        if pode and flag in marcas:
                            return True
                        if cruza and self._sufixo(raiz, exige=flag, sugerindo=sugerindo):
                            return True
                        break  # as outras regras da mesma marca e do mesmo grupo dão no mesmo
        return False

    def _certa_dic(self, p: str, sugerindo: bool = False) -> bool:
        if p in self.proibidas:
            return False
        marcas = self.flags.get(p)
        if marcas is not None:
            return not (sugerindo and self.nao_sugerir_flag and self.nao_sugerir_flag in marcas)
        return self._sufixo(p, sugerindo=sugerindo) or self._prefixo(p, sugerindo=sugerindo)

    def _certa_forma(self, p: str, sugerindo: bool = False) -> bool:
        return p in self.pessoal or p in self.da_base or self._certa_dic(p, sugerindo)

    def _certa_caixa(self, p: str, sugerindo: bool = False) -> bool:
        """Como o Hunspell: 'Casa' vale se 'casa' vale; 'CASA', se 'casa' ou 'Casa' valem;
        mas 'brasil' não vale por causa de 'Brasil'."""
        if self._certa_forma(p, sugerindo):
            return True
        if p[0].isupper():
            if len(p) == 1 or p[1:].islower() or not any(c.isalpha() for c in p[1:]):
                return self._certa_forma(p.lower(), sugerindo)
            if p.isupper():
                return (self._certa_forma(p.lower(), sugerindo)
                        or self._certa_forma(p.capitalize(), sugerindo))
        return False

    def _certa(self, p: str, sugerindo: bool = False, nivel: int = 0) -> bool:
        if self._certa_caixa(p, sugerindo):
            return True
        if nivel > 2:
            return False
        # quebras do .aff (^ex-, ^pós-, -alvo$...; todas com hífen): confere as partes
        for q in (self.quebras if "-" in p else ()):
            if q.startswith("^") and len(q) > 1:
                corpo = q[1:]
                if len(p) > len(corpo) and p.startswith(corpo) and self._certa(p[len(corpo):], sugerindo, nivel + 1):
                    return True
            elif q.endswith("$") and len(q) > 1:
                corpo = q[:-1]
                if len(p) > len(corpo) and p.endswith(corpo) and self._certa(p[:-len(corpo)], sugerindo, nivel + 1):
                    return True
        if "'" in p:  # d'água, pau-d'arco
            partes = [x for x in p.split("'") if x]
            return bool(partes) and all(len(x) == 1 or self._certa(x, sugerindo, nivel + 1) for x in partes)
        return False

    def certa(self, palavra: str) -> bool:
        p = unicodedata.normalize("NFC", palavra.strip()).replace("’", "'")
        if not p or len(p) > MAX_PALAVRA:
            return True
        if p in self.cache:
            return self.cache[p]
        ok = self._certa(p)
        if len(self.cache) > 200_000:
            self.cache.clear()
        self.cache[p] = ok
        return ok

    # ---------- sugestões ----------
    def _valida_sug(self, c: str) -> bool:
        if " " in c:
            return all(x and self._certa(x, True) for x in c.split(" "))
        return self._certa(c, True)

    def _edicoes(self, p: str):
        """(candidata, custo) a uma edição de distância."""
        letras = self.tentar or "abcdefghijklmnopqrstuvwxyzáàâãéêíóôõúüç"
        n = len(p)
        for i in range(n):  # sobra uma letra
            custo = 1.1 if i and p[i] == p[i - 1] else 1.45
            yield p[:i] + p[i + 1:], custo
        for i in range(n - 1):  # letras invertidas
            if p[i] != p[i + 1]:
                yield p[:i] + p[i + 1] + p[i] + p[i + 2:], 1.2
        for i in range(n):  # letra trocada
            for c in letras:
                if c != p[i]:
                    base_i, base_c = sem_acento(p[i]), sem_acento(c)
                    if base_i == base_c:
                        custo = 0.6
                    elif c in VIZINHAS.get(base_i, ()):
                        custo = 1.3
                    else:
                        custo = 1.65
                    yield p[:i] + c + p[i + 1:], custo
        for i in range(n + 1):  # falta uma letra
            for c in letras:
                custo = 1.15 if (i and p[i - 1] == c) or (i < n and p[i] == c) else 1.5
                yield p[:i] + c + p[i:], custo
        for i in range(1, n):  # faltou o espaço
            yield p[:i] + " " + p[i:], 2.4
        for i in range(n):  # letra fora do lugar (duas posições)
            for j in (i + 2, i + 3):
                if j < n:
                    yield p[:i] + p[i + 1:j + 1] + p[i] + p[j + 1:], 1.7

    def _acentos(self, p: str, limite: int = 3):
        """Variações só de acento e cedilha (MAP), até `limite` letras trocadas."""
        pos = [i for i, c in enumerate(p) if c in self.mapa]
        saida: list[tuple[str, float]] = []

        def andar(ini: int, atual: str, trocas: int) -> None:
            if len(saida) > 3000:
                return
            for k in range(ini, len(pos)):
                i = pos[k]
                for c in self.mapa[p[i]]:
                    nova = atual[:i] + c + atual[i + 1:]
                    saida.append((nova, 0.45 + 0.15 * (trocas + 1)))
                    if trocas + 1 < limite:
                        andar(k + 1, nova, trocas + 1)

        andar(0, p, 0)
        return saida

    def _rep(self, p: str):
        for de, para in self.rep:
            ancora_ini, ancora_fim = de.startswith("^"), de.endswith("$")
            alvo = de.strip("^$")
            if not alvo:
                continue
            custo = 1.6 if " " in para else 0.9  # "in" -> "não ": possível, mas raro
            if ancora_ini:
                if p.startswith(alvo) and (not ancora_fim or p == alvo):
                    yield para + p[len(alvo):], custo
                continue
            if ancora_fim:
                if p.endswith(alvo):
                    yield p[:len(p) - len(alvo)] + para, custo
                continue
            i = p.find(alvo)
            while i >= 0:
                yield p[:i] + para + p[i + len(alvo):], custo
                i = p.find(alvo, i + 1)

    def sugerir(self, palavra: str, maximo: int = 5) -> list[str]:
        p = unicodedata.normalize("NFC", palavra.strip()).replace("’", "'")
        if not p or len(p) > MAX_PALAVRA:
            return []
        caixa = ""
        if len(p) > 1 and p.isupper():
            caixa = "alta"
        elif p[0].isupper() and (p[1:].islower() or len(p) == 1):
            caixa = "inicial"
        base = p.lower() if caixa else p
        achadas: dict[str, float] = {}
        vistas: set[str] = {base}

        def provar(c: str, custo: float) -> None:
            if c in vistas:
                if c in achadas and custo < achadas[c]:
                    achadas[c] = custo
                return
            vistas.add(c)
            if c.strip() and self._valida_sug(c):
                achadas[c] = custo

        # maiúscula que faltou (brasil -> Brasil)
        if base.islower():
            provar(base.capitalize(), 0.3)
        for c, custo in self._rep(base):
            provar(c, custo)
        for c, custo in self._acentos(base):
            provar(c, custo)
        for c, custo in self._edicoes(base):
            provar(c, custo)
        # a palavra achada com uma edição pode ter faltado também o acento (previlegio -> privilégio)
        for c, custo in sorted(achadas.items(), key=lambda it: it[1])[:20]:
            if " " not in c:
                for a, custo_a in self._acentos(c, 1):
                    provar(a, custo + custo_a)
        # duas edições (acento ou REP + uma edição; depois duas edições baratas), só se nada
        # apareceu com uma
        if not achadas:
            prazo = time.monotonic() + 0.8
            sementes = [c for c, _ in self._rep(base)] + [c for c, _ in self._acentos(base, 1)]
            for s in sementes:
                if time.monotonic() > prazo:
                    break
                for c, custo in self._edicoes(s):
                    if " " not in c:
                        provar(c, custo + 0.9)
            if not achadas:
                for s, custo_s in list(self._edicoes(base)):
                    if time.monotonic() > prazo:
                        break
                    if " " in s:
                        continue
                    n = len(s)
                    for i in range(n):
                        provar(s[:i] + s[i + 1:], custo_s + 1.3)
                    for i in range(n - 1):
                        provar(s[:i] + s[i + 1] + s[i] + s[i + 2:], custo_s + 1.2)

        def nota(item: tuple[str, float]) -> float:
            c, custo = item
            uso = self.frequencia.get(c.lower(), 0)
            duas = 0.0
            if " " in c:  # duas palavras (da tabela REP ou do espaço que faltou) vêm depois
                uso = min(self.frequencia.get(x.lower(), 0) for x in c.split(" "))
                duas = 0.8
            mesma_inicial = 0 if c[:1].lower() == base[:1].lower() else 0.25
            return custo + duas + mesma_inicial - 0.12 * math.log1p(uso)

        notas = sorted(((nota(it), it[0]) for it in achadas.items()))
        # só as que não ficam muito atrás da melhor (voce: você, vice; não boce, coce, doce...)
        ordem = [c for n, c in notas if n <= notas[0][0] + 1.0] if notas else []
        saida: list[str] = []
        for c in ordem:
            if caixa == "alta":
                c = c.upper()
            elif caixa == "inicial":
                c = c[:1].upper() + c[1:]
            if c != p and c not in saida:
                saida.append(c)
            if len(saida) >= maximo:
                break
        return saida

    # ---------- dicionário pessoal ----------
    def adicionar(self, palavra: str) -> bool:
        p = unicodedata.normalize("NFC", palavra.strip()).replace("’", "'")
        if not p or len(p) > MAX_PALAVRA or not RE_PALAVRA.fullmatch(p):
            return False
        with self.trava:
            self.pessoal.add(p)
            self.cache.clear()
            cabeca = ("# Dicionário pessoal da verificação ortográfica (página Escrever).\n"
                      "# Uma palavra por linha; o botão \"Adicionar ao dicionário\" grava aqui.\n")
            PESSOAL.write_text(cabeca + "".join(x + "\n" for x in sorted(self.pessoal, key=str.lower)),
                               encoding="utf-8")
        return True


_VERIFICADOR: Verificador | None = None
_TRAVA_CARGA = threading.Lock()


def verificador() -> Verificador:
    """O verificador carregado (a primeira chamada lê o dicionário: alguns segundos)."""
    global _VERIFICADOR
    with _TRAVA_CARGA:
        if _VERIFICADOR is None:
            v = Verificador()
            v.carregar()
            _VERIFICADOR = v
    return _VERIFICADOR


def disponivel() -> bool:
    return AFF.is_file() and DIC.is_file()


def aquecer() -> None:
    """Carrega o dicionário em segundo plano, assim que o servidor abre."""
    if disponivel():
        try:
            verificador()
        except Exception as erro:  # sem verificação, o Escrever continua funcionando
            print(f"Ortografia: não consegui carregar o dicionário ({erro})", flush=True)


if __name__ == "__main__":  # teste rápido: python sistema/ortografia.py palavra1 palavra2
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    t0 = time.monotonic()
    v = verificador()
    print(f"carregado em {time.monotonic() - t0:.1f}s · {len(v.flags)} radicais · "
          f"{len(v.da_base)} palavras aceitas da base")
    for w in sys.argv[1:]:
        t0 = time.monotonic()
        ok = v.certa(w)
        s = [] if ok else v.sugerir(w)
        print(f"{w}: {'certa' if ok else 'ERRADA'} {s} ({(time.monotonic() - t0) * 1000:.0f} ms)")
