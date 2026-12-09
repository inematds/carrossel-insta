import json
import shutil
import tempfile
import unittest
import zipfile
from argparse import Namespace
from pathlib import Path

from PIL import Image

import motor


class MotorTest(unittest.TestCase):
    def setUp(self):
        pasta = tempfile.TemporaryDirectory()
        self.addCleanup(pasta.cleanup)
        self.raiz = Path(pasta.name)
        self.entrada = self.raiz / "entrada"
        shutil.copytree(Path(__file__).resolve().parents[1] / "exemplos", self.entrada)
        self.roteiro = self.entrada / "roteiro.json"
        self.pacote = self.raiz / "montado"
        self.doc = motor.ler(self.roteiro)

    def preparar(self):
        self.doc["pauta"]["notas"] = dict.fromkeys(motor.CRITERIOS, 4)
        motor.gravar(self.roteiro, self.doc)
        motor.construir(self.roteiro, self.pacote)

    def test_demo_apenas_local(self):
        with self.assertRaisesRegex(ValueError, "abaixo do corte"):
            motor.construir(self.roteiro, self.pacote)
        motor.construir(self.roteiro, self.pacote, demonstracao=True)
        motor.aprovar(self.pacote, "Teste")
        with self.assertRaisesRegex(ValueError, "Demonstração"):
            motor.pacote(self.pacote, "Teste", "instagram", self.raiz / "teste.zip")

    def test_arquivo_fora_da_pasta(self):
        self.doc["slides"][0]["imagem"] = "../arquivo.png"
        (self.raiz / "arquivo.png").touch()
        with self.assertRaisesRegex(ValueError, "dentro da pasta"):
            motor.validar(self.doc, self.entrada)

    def test_ordem_aprovacao_e_exportacao(self):
        self.preparar()
        saida = self.raiz / "teste.zip"
        with self.assertRaises(FileNotFoundError):
            motor.pacote(self.pacote, "Teste", "instagram", saida)
        with Image.open(self.pacote / "imagens/01.png") as img:
            self.assertEqual(img.size, (1080, 1350))
        self.assertTrue((self.pacote / "carrossel.pdf").read_bytes().startswith(b"%PDF-"))
        self.assertIn('src="visual/01.jpg"', (self.pacote / "index.html").read_text())
        motor.aprovar(self.pacote, "Teste")
        motor.pacote(self.pacote, "Teste", "instagram", saida)
        with zipfile.ZipFile(saida) as zipado:
            meta = json.loads(zipado.read("metricool.json"))
            self.assertEqual(meta["modo"], "rascunho")
            self.assertEqual(meta["imagens_em_ordem"], [f"imagens/0{i}.png" for i in range(1, 4)])
        (self.pacote / "legenda.txt").write_text("alterada")
        with self.assertRaisesRegex(ValueError, "mudou desde"):
            motor.pacote(self.pacote, "Teste", "instagram", self.raiz / "outra.zip")

    def test_historico_e_janelas(self):
        self.preparar()
        motor.aprovar(self.pacote, "Teste")
        args = Namespace(pasta=self.pacote, rede="instagram", banco=self.raiz / "test.sqlite",
                         link="https://example.com/carrossel", id=self.doc["id"], janela="24h",
                         alcance=100, compartilhamentos=12, salvamentos=8)
        motor.registrar(args)
        motor.registrar(args)
        motor.medir(args)
        args.compartilhamentos = 20
        motor.medir(args)
        args.janela = "7d"
        motor.medir(args)
        linhas = motor.resumo(args)
        self.assertEqual({x["janela"] for x in linhas}, {"24h", "7d"})
        self.assertEqual(linhas[0]["compartilhamentos_por_100"], 20)
        args.link += "-alterado"
        with self.assertRaisesRegex(ValueError, "outro registro"):
            motor.registrar(args)
