# Ficha: o que absorver do Plateful 1.3.18 na mesa cheia

Criada em 24/12/2026, atualizada em 29/12/2026 (UTC). Situação: **2 tiaras + 4 unicórnios fatiados com as malhas reais no Bambu Studio 2.8.0, sem erro. Busca ligada ao mesa.py. Nada foi impresso.**

## Resultado de 29/12: 2 tiaras + 4 unicórnios na A1
Malhas reais, PETG, sem brim e sem auto-arranjo:

| Medida no G-code | Bambu Studio 2.8.0 | Orca 2.5.3 |
|---|---:|---:|
| Tempo | 5h51 | 5h58 |
| Material | 144,27 g | 144,26 g |
| Menor distância entre peças, 1ª camada | 3,88 mm | 3,88 mm |
| Menor distância até a borda, 1ª camada | 1,95 mm | 1,95 mm |

- As 6 peças ficam separadas, nas posições originais e fora das zonas reservadas da A1.
- **Brim:** no Orca, o brim automático uniu as 6 peças e invadiu a zona frontal, sem nenhum aviso. No Bambu Studio 2.8.0 ele não apareceu. Manter o brim desligado.
- **Avisos no Bambu Studio:** mesa quente para o PETG (o texto trata de impressora fechada) e timelapse tradicional. Os dois também saem em placas de teste com outras peças; não vêm deste arranjo.
- **Ligação ao mesa.py:** um comando à parte, `mesa_mista.py`, importa o mesa.py sem alterá-lo. Três placas com peças sintéticas fatiaram sem erro no Orca e no Bambu Studio 2.8.0. Ele não está neste repositório.
- **Não conferido:** Bambu Studio 2.9.2, impressão, articulações do unicórnio em PETG, adesão da tiara sem brim, e o `mesa_mista.py` com as malhas reais. O Anderson cancelou a peça de teste e a placa de prova.
- **9 unicórnios:** em 28/12 couberam com a malha real a 3,04 mm entre peças, mas a só 0,57 mm da borda; com 1 mm de borda cabem 8. A decisão continua: 8 por placa.

As seções abaixo são o registro de 24/12, exceto onde indicado.

## Decisão do Anderson (validação)
- **Absorver só a busca a partir do arranjo do mesa.py.** O encaixe do zero saiu do módulo.
- **Ganho real: 2 tiaras + 4 unicórnios na A1.**
- **9º unicórnio: não adotar** sem teste com o STL real. Vale 8 por placa.

## Resposta
**Sim, mas só uma parte.** O motor do Plateful não substitui o mesa.py: do zero, empatou ou perdeu nas peças reais. O que vale absorver é a busca que deixa as peças se sobreporem e depois as afasta, partindo do arranjo do mesa.py.

## Números (contornos reais, tirados dos desenhos do relatório de 19/12)
| Caso | mesa.py | Plateful do zero (40 s) | mesa.py + busca absorvida |
|---|---:|---:|---:|
| Unicórnio, A1 | 8 | 8 | **9** (3 de 3 tentativas de até 85 s) |
| Unicórnio, C5 | 9 | 8 | 9 (não achou 10) |
| Tiara, A1 | 2 | 1 | 2 tiaras **+ 4 unicórnios** (3 de 3, em 3 s; não achou 5) |

Ganho calculado em 24/12, antes de fatiar:
- 9 unicórnios: cerca de 10h29 por placa. O tempo por peça fica igual. O ganho é em trocas: 100 unicórnios passam de 13 para 12 placas.
- 2 tiaras + 4 unicórnios: cerca de 5h45, contra 5h55 em duas placas, e uma troca de placa a menos.

## Conferido
- Régua justa: os três arranjos do mesa.py passam nas mesmas regras usadas aqui.
- Folga, borda e zonas proibidas da A1 refeitas por um conferidor independente do motor.
- O conferidor pegou um erro na primeira versão deste módulo (quina das zonas), corrigido e retestado.
- O módulo recebe contornos e devolve posições; só grava SVG, se pedido.
- Licença MIT lida dentro do pacote 1.3.18. O arquivo LICENSE vai junto e deve permanecer.

## Não conferido em 24/12 (ver o resultado de 29/12)
- STL originais, fatiamento e impressão destes arranjos.
- O código do mesa.py, que está no PC, e a integração com ele.
- Folga exata: o traço das imagens engorda as peças. Usei 2,2 mm no traço, a régua em que o arranjo do próprio mesa.py passa. Com 2,5 mm o 9º unicórnio não coube; as 2 tiaras + 4 couberam.

## Riscos e proposta
1. **9º unicórnio no limite.** Refazer com o STL e folga de 3 mm; só reavaliar se couber e o Bambu Studio fatiar sem aviso.
2. **Mistura exige o mesmo filamento.** A tiara é PETG preto. Usar só se o unicórnio aceitar o mesmo material e cor.
3. **Mais peças numa única falha.** Registrar as perdas antes de adotar placas de 10 h.
4. **Copiar código de versão nova.** Da 1.7.0 em diante é não comercial. Copiar só da 1.3.18.

## Como chamar a busca direto
Manter o mesa.py como está e chamar isto depois dele, numa cópia:

    from encaixe_plus import melhorar
    r = melhorar(formas_posicionadas, [unicornio] * 4, mesa="A1", folga=3.0, borda=0.0, tempo=85, semente=0)
    # r = None (não achou) ou, para cada peça: (giro, dx, dy, forma final)

`formas_posicionadas` são os contornos Shapely já no lugar, em mm. A busca depende de sorte: rodar 3 ou 4 sementes.

## Tarefas da equipe
- **Gemini (licença e fonte):** confirmar em pypi.org/project/plateful/1.3.18 que a licença é MIT e que na 1.7.0 passou a PolyForm Noncommercial. Conferir se basta manter o LICENSE para uso comercial. Atenção: a etiqueta v1.3.18 no GitHub hoje traz a licença não comercial; o MIT está no pacote do PyPI.
- **ChatGPT (hipóteses):** (a) girar de 5 em 5 graus acha o 10º na C5? (b) que outras peças pequenas em PETG preto cabem dentro da tiara? (c) a partir de que taxa de falha 9 por placa deixa de valer?
- **Muse (validação):** aprovar ou reprovar 2 tiaras + 4 unicórnios. O fatiamento com a malha real já saiu (29/12).
