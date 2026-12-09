#!/usr/bin/env python3
"""Motor local de carrosséis com aprovação por versão."""
import argparse
import hashlib
import html
import json
import re
import sqlite3
import tempfile
import zipfile
from contextlib import closing
from pathlib import Path
from urllib.parse import urlsplit

from PIL import Image, ImageDraw, ImageFont, ImageOps

CRITERIOS = ("surpresa", "publico", "imagem", "fonte", "relevancia")
FORMATOS = ("passo-a-passo", "comparacao", "estudo-de-caso", "lancamento",
            "noticia", "checklist", "catalogo", "historia")
JANELAS = ("24h", "7d")
MEDIDAS = ("alcance", "compartilhamentos", "salvamentos")
FONTES = ("DejaVuSans-Bold.ttf", "DejaVuSans.ttf")
TAMANHO = (1080, 1350)


def exigir(condicao, mensagem):
    if not condicao:
        raise ValueError(mensagem)


def texto(objeto, chave, limite):
    valor = objeto.get(chave)
    exigir(isinstance(valor, str) and 0 < len(valor.strip()) <= limite,
           f"{chave}: informe de 1 a {limite} caracteres")
    return valor.strip()


def url(valor):
    partes = urlsplit(valor)
    exigir(partes.scheme in ("http", "https") and partes.hostname,
           f"URL HTTP(S) inválida: {valor}")
    return valor


def ler(caminho):
    return json.loads(caminho.read_text(encoding="utf-8"))


def gravar(caminho, valor):
    caminho.write_text(json.dumps(valor, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def avaliar(pauta):
    teste = texto(pauta, "por_que_compartilhar", 350)
    notas = pauta.get("notas", {})
    exigir(isinstance(notas, dict) and all(type(notas.get(k)) is int and 1 <= notas[k] <= 5
           for k in CRITERIOS), "Cada um dos cinco critérios precisa de uma nota inteira de 1 a 5")
    total = sum(notas[k] for k in CRITERIOS)
    return {"nota": total, "produzir": total >= 19 and notas["relevancia"] >= 3,
            "por_que_compartilhar": teste}


def validar(doc, base):
    exigir(isinstance(doc, dict), "O documento deve ser um objeto JSON")
    slug = texto(doc, "id", 64)
    exigir(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug), "ID use letras minúsculas, números e hífens")
    texto(doc, "marca", 36)
    texto(doc, "legenda", 2200)
    exigir(doc.get("formato") in FORMATOS, "Formato editorial desconhecido")
    exigir(isinstance(doc.get("pauta"), dict), "Informe a pauta")
    avaliar(doc["pauta"])
    slides = doc.get("slides")
    exigir(isinstance(slides, list) and 2 <= len(slides) <= 10, "Inclua de 2 a 10 slides")
    imagens = []
    for slide in slides:
        exigir(isinstance(slide, dict), "Cada slide deve ser um objeto JSON")
        texto(slide, "titulo", 85)
        texto(slide, "texto", 270)
        texto(slide, "alt", 250)
        fonte = slide.get("fonte")
        if fonte is not None:
            exigir(isinstance(fonte, str), "Informe a URL da fonte")
            url(fonte)
        imagem = (base / texto(slide, "imagem", 350)).resolve()
        exigir(imagem.is_relative_to(base) and imagem.is_file(),
               "A imagem deve existir dentro da pasta do roteiro")
        imagens.append(imagem)
    return imagens


def linhas(draw, frase, fonte, largura):
    resultado = []
    for paragrafo in frase.splitlines():
        atual = ""
        for palavra in paragrafo.split():
            teste = f"{atual} {palavra}".strip()
            if atual and draw.textlength(teste, font=fonte) > largura:
                resultado.append(atual)
                atual = palavra
            else:
                atual = teste
        resultado.append(atual)
    return "\n".join(resultado)


def bloco(draw, frase, pos, limites, pesos, cor):
    largura, altura = limites
    nome, maximo, minimo = pesos
    for tamanho in range(maximo, minimo - 1, -1):
        fonte = ImageFont.truetype(nome, tamanho)
        conteudo = linhas(draw, frase, fonte, largura)
        x0, y0, x1, y1 = draw.multiline_textbbox((0, 0), conteudo, font=fonte, spacing=10)
        if x1 - x0 <= largura and y1 - y0 <= altura:
            draw.multiline_text((pos[0] - x0, pos[1] - y0), conteudo, font=fonte,
                                fill=cor, spacing=10)
            return
    raise ValueError(f"Texto não cabe com fonte legível: {frase[:70]}")


def desenhar(item, imagem, marca, indice, total):
    card = Image.new("RGB", TAMANHO, "#111322")
    draw = ImageDraw.Draw(card)
    bold, normal = FONTES
    draw.rectangle((54, 55, 130, 63), fill="#facc15")
    bloco(draw, item["titulo"], (54, 95), (972, 220), (bold, 76, 49), "white")
    with Image.open(imagem) as original:
        foto = ImageOps.exif_transpose(original).convert("RGB")
        foto = ImageOps.contain(foto, (972, 610))
        draw.rectangle((54, 343, 1025, 952), fill="#202538")
        card.paste(foto, (54 + (972-foto.width)//2, 343 + (610-foto.height)//2))
    bloco(draw, item["texto"], (54, 986), (972, 235), (normal, 43, 33), "#eef0f5")
    draw.line((54, 1255, 1026, 1255), fill="#46506b", width=2)
    bloco(draw, marca, (54, 1280), (700, 35), (bold, 27, 22), "#facc15")
    draw.text((1026, 1295), f"{indice:02d}/{total:02d}", font=ImageFont.truetype(normal, 28),
              anchor="rm", fill="#eef0f5")
    return card


def pagina(doc):
    escape = html.escape
    slides = []
    for indice, item in enumerate(doc["slides"], 1):
        fonte = item.get("fonte")
        creditos = f'<a href="{escape(fonte)}">Fonte do slide</a>' if fonte else ""
        slides.append(f'<article><h2>{escape(item["titulo"])}</h2>'
                      f'<img src="visual/{indice:02d}.jpg" alt="{escape(item["alt"])}">'
                      f'<p>{escape(item["texto"])}</p>{creditos}</article>')
    return ('<!doctype html><html lang="pt-BR"><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{escape(doc["marca"])}</title><style>body{{margin:0;background:#111322;'
            'color:#fff;font:1rem system-ui}main{max-width:76rem;margin:auto;padding:1rem}'
            'section{display:flex;overflow:auto;gap:1rem;scroll-snap-type:x mandatory}'
            'article{flex:0 0 min(86%,27rem);scroll-snap-align:start}img{width:100%;height:auto}'
            'a{color:#facc15}p{white-space:pre-line}</style>'
            f'<main><h1>{escape(doc["marca"])}</h1><section tabindex="0" aria-label="Slides">'
            + "".join(slides) + '</section></main></html>')


def construir(roteiro, destino, demonstracao=False):
    doc = ler(roteiro)
    imagens = validar(doc, roteiro.resolve().parent)
    exigir(avaliar(doc["pauta"])["produzir"] or demonstracao, "Pauta abaixo do corte editorial")
    destino = destino.resolve()
    exigir(not destino.exists(), "A pasta de saída já existe. Escolha uma nova versão.")
    destino.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=destino.parent, prefix=".carrossel-") as temporaria:
        raiz = Path(temporaria) / "pacote"
        (raiz / "imagens").mkdir(parents=True)
        (raiz / "visual").mkdir()
        cards = []
        for indice, (item, imagem) in enumerate(zip(doc["slides"], imagens), 1):
            card = desenhar(item, imagem, doc["marca"], indice, len(imagens))
            card.save(raiz / "imagens" / f"{indice:02d}.png", optimize=True)
            with Image.open(imagem) as original:
                foto_web = ImageOps.contain(ImageOps.exif_transpose(original).convert("RGB"), (972, 610))
                foto_web.save(raiz / "visual" / f"{indice:02d}.jpg", quality=86)
            cards.append(card)
        cards[0].save(raiz / "carrossel.pdf", save_all=True, append_images=cards[1:], resolution=144)
        miniaturas = [ImageOps.contain(card, (260, 325)) for card in cards]
        colunas = min(4, len(cards))
        quadro = Image.new("RGB", (260 * colunas, 325 * ((len(cards) + colunas - 1) // colunas)))
        for i, mini in enumerate(miniaturas):
            quadro.paste(mini, ((i % colunas) * 260, (i // colunas) * 325))
        quadro.save(raiz / "previa.jpg", quality=89)
        (raiz / "index.html").write_text(pagina(doc), encoding="utf-8")
        (raiz / "legenda.txt").write_text(doc["legenda"].strip() + "\n", encoding="utf-8")
        gravar(raiz / "roteiro.json", doc)
        if demonstracao:
            (raiz / "DEMONSTRACAO").touch()
        raiz.rename(destino)


def versao(pasta):
    doc = ler(pasta / "roteiro.json")
    caminho = [pasta / nome for nome in ("roteiro.json", "legenda.txt", "carrossel.pdf", "index.html", "previa.jpg")]
    caminho.extend(pasta / "imagens" / f"{i:02d}.png" for i in range(1, len(doc["slides"]) + 1))
    caminho.extend(pasta / "visual" / f"{i:02d}.jpg" for i in range(1, len(doc["slides"]) + 1))
    digest = hashlib.sha256(b"demo" if (pasta / "DEMONSTRACAO").exists() else b"producao")
    for arquivo in caminho:
        digest.update(hashlib.sha256(arquivo.read_bytes()).digest())
    return doc, digest.hexdigest(), caminho


def aprovar(pasta, pessoa):
    exigir(bool(pessoa.strip()), "Informe o responsável pela aprovação")
    _, hash_arte, _ = versao(pasta)
    with (pasta / "aprovacao.json").open("x", encoding="utf-8") as arquivo:
        json.dump({"sha256": hash_arte, "responsavel": pessoa.strip()}, arquivo, ensure_ascii=False)
    return hash_arte


def pacote(pasta, conta, rede, destino):
    doc, hash_arte, caminhos = versao(pasta)
    exigir(not (pasta / "DEMONSTRACAO").exists(), "Demonstração: exportação para publicação bloqueada")
    exigir(bool(conta.strip()), "Informe a marca/conta de destino")
    aprovacao = ler(pasta / "aprovacao.json")
    exigir(aprovacao["sha256"] == hash_arte, "A peça mudou desde a aprovação")
    legenda = re.sub(r"https?://[^\s]+", "", (pasta / "legenda.txt").read_text()).strip()
    exigir(bool(legenda), "A legenda do Metricool ficou vazia")
    media = [p.relative_to(pasta).as_posix() for p in caminhos if p.suffix == ".png"]
    dados = {"id": doc["id"], "versao": hash_arte, "conta": conta, "rede": rede,
             "modo": "rascunho", "legenda": legenda, "imagens_em_ordem": media}
    with zipfile.ZipFile(destino, "x", compression=zipfile.ZIP_DEFLATED) as saida:
        saida.writestr("metricool.json", json.dumps(dados, ensure_ascii=False, indent=2))
        saida.writestr("legenda.txt", legenda + "\n")
        for arquivo, nome in zip((p for p in caminhos if p.suffix == ".png"), media):
            saida.write(arquivo, nome)
    return dados


def banco(caminho):
    db = sqlite3.connect(caminho)
    db.executescript("""
        PRAGMA foreign_keys=ON;
        CREATE TABLE IF NOT EXISTS posts (
            id TEXT NOT NULL, versao TEXT NOT NULL, formato TEXT NOT NULL,
            rede TEXT NOT NULL, link TEXT NOT NULL UNIQUE, PRIMARY KEY (id, rede)
        );
        CREATE TABLE IF NOT EXISTS medidas (
            id TEXT NOT NULL, rede TEXT NOT NULL, janela TEXT, alcance INTEGER,
            compartilhamentos INTEGER, salvamentos INTEGER,
            PRIMARY KEY (id, rede, janela), FOREIGN KEY (id, rede) REFERENCES posts(id, rede)
        );
    """)
    return db


def registrar(args):
    doc, hash_arte, _ = versao(args.pasta)
    exigir(not (args.pasta / "DEMONSTRACAO").exists(), "Demonstração não pode entrar no histórico real")
    exigir(ler(args.pasta / "aprovacao.json")["sha256"] == hash_arte, "Versão sem aprovação válida")
    registro = (doc["id"], hash_arte, doc["formato"], args.rede, url(args.link))
    with closing(banco(args.banco)) as db, db:
        db.execute("BEGIN IMMEDIATE")
        existente = db.execute("SELECT * FROM posts WHERE id = ? AND rede = ?", (doc["id"], args.rede)).fetchone()
        exigir(not existente or existente == registro, "ID já associado a outro registro de publicação")
        if not existente:
            db.execute("INSERT INTO posts VALUES (?,?,?,?,?)", registro)


def medir(args):
    valores = [getattr(args, chave) for chave in MEDIDAS]
    exigir(all(valor >= 0 for valor in valores), "As métricas devem ser valores não negativos")
    with closing(banco(args.banco)) as db, db:
        db.execute("""INSERT INTO medidas VALUES (?,?,?,?,?,?) ON CONFLICT(id,rede,janela)
                    DO UPDATE SET alcance=excluded.alcance, compartilhamentos=excluded.compartilhamentos,
                    salvamentos=excluded.salvamentos""", (args.id, args.rede, args.janela, *valores))


def resumo(args):
    with closing(banco(args.banco)) as db:
        db.row_factory = sqlite3.Row
        return [dict(item) for item in db.execute("""
            SELECT formato, rede, janela, count(*) AS amostra, sum(alcance) AS alcance,
                sum(compartilhamentos) AS compartilhamentos, sum(salvamentos) AS salvamentos,
                round(100.0 * sum(compartilhamentos) / nullif(sum(alcance),0),2) AS compartilhamentos_por_100
            FROM posts JOIN medidas USING (id, rede) GROUP BY formato, rede, janela ORDER BY rede, formato, janela
        """)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="acao", required=True)
    avaliar_cmd = sub.add_parser("avaliar")
    avaliar_cmd.add_argument("roteiro", type=Path)
    montar = sub.add_parser("montar")
    montar.add_argument("roteiro", type=Path)
    montar.add_argument("saida", type=Path)
    montar.add_argument("--demonstracao", action="store_true")
    revisar = sub.add_parser("aprovar")
    revisar.add_argument("pasta", type=Path)
    revisar.add_argument("--responsavel", required=True)
    exportar = sub.add_parser("metricool")
    exportar.add_argument("pasta", type=Path)
    exportar.add_argument("zip", type=Path)
    exportar.add_argument("--conta", required=True)
    registrar_cmd = sub.add_parser("registrar")
    registrar_cmd.add_argument("pasta", type=Path)
    registrar_cmd.add_argument("--link", required=True)
    for cmd in (exportar, registrar_cmd):
        cmd.add_argument("--rede", choices=("instagram", "tiktok", "facebook", "linkedin"), default="instagram")
    medir_cmd = sub.add_parser("medir")
    medir_cmd.add_argument("id")
    medir_cmd.add_argument("janela", choices=JANELAS)
    for medida in MEDIDAS:
        medir_cmd.add_argument(medida, type=int)
    medir_cmd.add_argument("--rede", choices=("instagram", "tiktok", "facebook", "linkedin"), default="instagram")
    relatorio = sub.add_parser("resumo")
    for cmd in (registrar_cmd, medir_cmd, relatorio):
        cmd.add_argument("--banco", required=True, type=Path)
    args = parser.parse_args()
    try:
        if args.acao == "avaliar":
            resultado = avaliar(ler(args.roteiro)["pauta"])
        elif args.acao == "montar":
            construir(args.roteiro, args.saida, args.demonstracao)
            resultado = str(args.saida / "previa.jpg")
        elif args.acao == "aprovar":
            resultado = aprovar(args.pasta, args.responsavel)
        elif args.acao == "metricool":
            resultado = pacote(args.pasta, args.conta, args.rede, args.zip)
        elif args.acao == "registrar":
            registrar(args)
            resultado = "Publicação registrada"
        elif args.acao == "medir":
            medir(args)
            resultado = "Métricas registradas"
        else:
            resultado = resumo(args)
        print(json.dumps(resultado, ensure_ascii=False, indent=2))
    except (ValueError, OSError, KeyError, AttributeError, sqlite3.Error) as erro:
        parser.exit(1, f"Erro: {erro}\n")


if __name__ == "__main__":
    main()
