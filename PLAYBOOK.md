# Playbook de implementação

## Da pasta vazia ao primeiro teste

1. Instale Python 3.10+, as fontes DejaVu e o Pillow conforme o README.
2. Rode a demonstração. Abra a prancha antes do PDF e confira que os três slides têm o mesmo arranjo.
3. Copie `exemplos/roteiro.json` para uma pasta de trabalho com suas imagens. O motor resolve as imagens a partir da pasta do roteiro. Use o campo `alt` para descrever o que a imagem pede que o leitor observe.
4. Confira as URLs de fontes primárias. Coloque ao menos uma prova visual real quando a pauta depender de um fato. Escreva por que uma pessoa enviaria o carrossel a outra.
5. Pontue de 1 a 5 surpresa, interesse do público, força visual, qualidade da fonte e relevância. O método começa em 19/25 e exige relevância de pelo menos 3/5. Guarde a decisão.
6. Monte, revise e aprove. A aprovação valida os mesmos arquivos que serão exportados. Se mudar o texto, faça uma nova versão. Se mudar de conta, examine a configuração do Planner antes de enviar.
7. Para redes, prepare um pacote Metricool e confira conta, rede, ordem, legenda e prévia no Planner. Confirme manualmente o agendamento. Registre a URL ao vivo. Uma resposta incerta exige conferência no calendário antes de repetir.
8. Registre métricas reais com 24 horas e 7 dias. Separe os resultados por rede e formato. Use o relatório semanal para propor uma mudança, como reduzir os slides de um tutorial ou colocar a prova antes do terceiro slide.

## Árvore

```text
motor.py                  comandos e layout
exemplos/                 roteiro e diagramas fictícios
tests/                    verificação local
guia/                     demonstração pública e documentação
saida/                    seu trabalho, ignorado pelo Git
historico.sqlite          seus resultados, ignorados pelo Git
```

## Pedido para sua IA

> Leia o README e o roteiro de exemplo. Prepare três propostas de carrossel para o público que eu descrever. Para cada proposta, diga por que alguém a compartilharia, mostre fontes primárias e dê as cinco notas. Construa apenas a proposta que eu aprovar. Preserve o título no topo, a imagem no meio e a explicação embaixo. Mostre a prancha e a legenda antes de montar o pacote Metricool.

Para aulas, troque a motivação de compartilhar por uma ação que a pessoa deve conseguir repetir. Para catálogo ou suporte, verifique se cada slide responde uma pergunta real.

## Rotina e expansão

Comece manualmente. Quando já houver regularidade, agende somente a seleção e a montagem no agendador do sistema. Registre data, pauta, nota, resultado e diretório em cada execução. Uma rodada sem pauta aprovada é um resultado válido. A aprovação e o envio continuam explícitos. Se construir integração com o Planner, use o ID e o hash do pacote como referência, confirme o estado externo antes de repetir e guarde o identificador retornado. O motor atual não chama o Planner nem lê métricas automaticamente.
