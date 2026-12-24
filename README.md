# carrossel-insta

[![Carrossel Insta](guia/assets/banner.jpg)](https://inematds.github.io/carrossel-insta/guia/)

[Guia](https://inematds.github.io/carrossel-insta/guia/) · [English](README.en.md) · [Español](README.es.md) · [Playbook](PLAYBOOK.md)

## O que é

**Você quer explicar uma ideia difícil sem perder quem lê no meio do caminho.** O Carrossel Insta é um kit gratuito que roda no seu computador e cuida de quatro coisas:

- **a pauta**: você dá cinco notas ao assunto e ele diz se vale montar;
- **os slides**: de 2 a 10, sempre com título no topo, imagem no meio e texto embaixo;
- **a entrega**: imagens para as redes, um PDF e uma página para o site, com a mesma sequência;
- **o resultado**: você anota os números do post em 24 horas e em 7 dias e compara.

As imagens e o texto são seus. O kit monta, guarda a versão aprovada e organiza os arquivos; quem publica é você.

🎬 Vídeo: em produção; entra no [guia](https://inematds.github.io/carrossel-insta/guia/#video) quando for publicado.

## Quanto custa

O guia e o kit são gratuitos, e montar os slides não cobra por uso. Se quiser ajuda da IA, você usa a assinatura que já tem do Claude Code ou do Codex. Para postar nas redes, precisa de conta no Metricool: confira o preço no site oficial.

- **🧠 IA:** Propõe três pautas com fontes e notas e pode rodar os comandos para você. Gasta o limite do seu plano. Dá para fazer essa parte à mão.
- **⚙️ Programa, sem IA:** Soma as notas, monta slides, PDF e página, registra a aprovação, prepara o pacote e guarda os resultados. Roda no seu computador, sem gastar IA.
- **🔌 Serviço externo:** O kit não chama nenhuma API. O Metricool é usado por você, no site dele, só para as redes. Confira o preço no site oficial.

## O que vem no kit

Este kit serve para transformar uma ideia difícil em um carrossel claro, com as suas imagens e o seu texto, pronto para redes, PDF e site. Para isso, você recebe:

**O que o programa faz**

- **[Nota da pauta](motor.py)**: soma as cinco notas que você dá ao assunto e diz se vale montar o carrossel.
- **[Montador de slides](motor.py)**: monta de 2 a 10 slides com título no topo, imagem no meio e texto embaixo, e avisa se o texto não couber.
- **[Saídas prontas](motor.py)**: gera imagens para as redes, um PDF, uma página para o site e uma prévia com todos os slides juntos.
- **[Aprovação da versão](motor.py)**: registra quem aprovou e barra o pacote das redes se a peça mudar depois disso.
- **[Pacote para o Metricool](motor.py)**: junta imagens em ordem e legenda sem links num arquivo compactado, para você abrir e montar o rascunho.
- **[Histórico de resultados](motor.py)**: guarda o link do post e os números que você anota em 24 horas e 7 dias, e compara por formato e rede.

**O que vem junto**

- **[Roteiro de exemplo](exemplos/roteiro.json)**: mostra como preencher pauta, legenda e slides; você copia e troca pelo seu conteúdo.
- **[Três figuras de exemplo](exemplos)**: ilustram o roteiro fictício, para você testar a montagem antes de usar as suas imagens.
- **[Playbook](PLAYBOOK.md)**: explica o caminho da pasta vazia ao primeiro teste e a rotina de medir e melhorar.
- **[Pedido pronto para a sua IA](PLAYBOOK.md)**: pede três propostas com fontes e notas, e manda construir só a que você aprovar.
- **[Testes automáticos](tests/test_motor.py)**: conferem se a montagem, a aprovação, o pacote e o histórico funcionam no seu computador.

## Instalação técnica

Python 3.10+, Pillow e DejaVu Sans/DejaVu Sans Bold no sistema. No Debian ou Ubuntu, as fontes vêm de `fonts-dejavu-core`. Em outros sistemas, instale as fontes DejaVu e confira que Pillow as encontra pelo nome.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python motor.py montar exemplos/roteiro.json saida/demo --demonstracao
```

Abra `saida/demo/previa.jpg` para revisar a sequência, `saida/demo/index.html` para navegar pelos slides e `saida/demo/carrossel.pdf` para ver o documento. O exemplo é fictício e não pode ser exportado para publicação.

## O processo, do início ao fim

| Passo | Comando / entrada | Quem |
|---|---|---|
| Escolher | Copie `exemplos/roteiro.json` e as imagens para uma pasta sua. Preencha a pauta, o motivo de compartilhamento, a legenda e as fontes. `python motor.py avaliar ROTEIRO` soma as notas de 1 a 5. | Editor ou agente pela assinatura |
| Montar | `python motor.py montar ROTEIRO SAIDA` monta de 2 a 10 slides quando a pauta soma 19/25 ou mais e relevância é pelo menos 3/5. | Motor |
| Revisar | Abra a prévia e leia a legenda. `python motor.py aprovar SAIDA --responsavel NOME` registra a versão. Para mudanças, monte em outra pasta e aprove a nova versão. | Editor |
| Exportar | `python motor.py metricool SAIDA entrega.zip --conta MARCA --rede instagram` gera PNGs ordenados, legenda sem URLs e manifesto de rascunho. Extraia o ZIP e abra um rascunho no Planner da marca indicada. | Motor e editor |
| Registrar | `python motor.py registrar SAIDA --link URL --banco historico.sqlite` guarda o link do post ao vivo. Acrescente `--rede` para outro destino. | Editor |
| Aprender | `python motor.py medir ID 24h 1000 30 22 --banco historico.sqlite` recebe alcance, compartilhamentos e salvamentos nessa ordem. Repita para `7d`, e rode `python motor.py resumo --banco historico.sqlite` para comparar formatos por rede e janela. | Editor e motor |

O ZIP **não é um formato de importação automática do Metricool**. Abra-o e use a ordem do manifesto no Planner. O motor associa a publicação a um ID por rede no histórico, com reexecução idempotente para o mesmo link e versão. Os dados nos comandos de exemplo são ilustrativos.

No HTML, leve também a pasta `visual/` para a hospedagem. O PDF é um documento vertical paginado. Confira o destino antes de publicar e adapte a proporção quando o canal exigir. O seletor de formato qualifica o roteiro e as métricas. O layout solicitado é compartilhado entre todos os formatos.

## Onde usar

- Instagram, Facebook ou TikTok, conforme o suporte a fotos da conta no Planner.
- LinkedIn como documento PDF para ensinar um processo ou resumir um caso.
- Site ou central de ajuda como sequência HTML.
- Aula, oficina ou onboarding como material de apoio em PDF ou HTML.
- Catálogo ou comparação de produtos com uma imagem e uma explicação por item.

## Verificar

```sh
python -m unittest discover -s tests -v
```

O teste usa arquivos locais e URLs reservadas para exemplo. Ele cobre as saídas, a trava de demonstração, a aprovação, o pacote, a invalidação após alteração e o histórico. A etapa externa é feita no Planner pelo operador.

## Roadmap

1. Pauta e revisão verificáveis, com fonte e decisão de produzir.
2. Pacote de rascunho Metricool e reaproveitamento do mesmo roteiro em PDF e HTML.
3. Histórico de resultados, para testar uma hipótese editorial por rodada.
4. Para quem precisar de agendamento integrado, implemente um adaptador somente depois de validar marca, mídia, status e deduplicação em uma conta de teste. Comece pelo [playbook](PLAYBOOK.md).
