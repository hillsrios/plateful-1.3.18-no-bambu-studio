# Ficha: o que absorver do Plateful 1.3.18 na mesa cheia

24/12/2026 (UTC). Situação: **protótipo pronto e medido; falta ligar ao mesa.py e fatiar os STL reais.**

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

Ganho calculado, ainda não fatiado:
- 9 unicórnios: cerca de 10h29 por placa. O tempo por peça fica igual. O ganho é em trocas: 100 unicórnios passam de 13 para 12 placas.
- 2 tiaras + 4 unicórnios: cerca de 5h45, contra 5h55 em duas placas, e uma troca de placa a menos.

## Conferido
- Régua justa: os três arranjos do mesa.py passam nas mesmas regras usadas aqui.
- Folga, borda e zonas proibidas da A1 refeitas por um conferidor independente do motor.
- O conferidor pegou um erro na primeira versão deste módulo (quina das zonas), corrigido e retestado.
- O módulo recebe contornos e devolve posições; só grava SVG, se pedido.
- Licença MIT lida dentro do pacote 1.3.18. O arquivo LICENSE vai junto e deve permanecer.

## Não conferido
- STL originais, fatiamento e impressão destes arranjos.
- O código do mesa.py, que está no PC, e a integração com ele.
- Folga exata: o traço das imagens engorda as peças. Usei 2,2 mm no traço, a régua em que o arranjo do próprio mesa.py passa. Com 2,5 mm o 9º unicórnio não coube; as 2 tiaras + 4 couberam.

## Riscos e proposta
1. **9º unicórnio no limite.** Refazer com o STL e folga de 3 mm; só reavaliar se couber e o Bambu Studio fatiar sem aviso.
2. **Mistura exige o mesmo filamento.** A tiara é PETG preto. Usar só se o unicórnio aceitar o mesmo material e cor.
3. **Mais peças numa única falha.** Registrar as perdas antes de adotar placas de 10 h.
4. **Copiar código de versão nova.** Da 1.7.0 em diante é não comercial. Copiar só da 1.3.18.

## Como ligar ao mesa.py
Manter o mesa.py como está e chamar isto depois dele, numa cópia:

    from encaixe_plus import melhorar
    r = melhorar(formas_posicionadas, [unicornio] * 4, mesa="A1", folga=3.0, borda=0.0, tempo=85, semente=0)
    # r = None (não achou) ou, para cada peça: (giro, dx, dy, forma final)

`formas_posicionadas` são os contornos Shapely já no lugar, em mm. A busca depende de sorte: rodar 3 ou 4 sementes.

## Tarefas da equipe
- **Gemini (licença e fonte):** confirmar em pypi.org/project/plateful/1.3.18 que a licença é MIT e que na 1.7.0 passou a PolyForm Noncommercial. Conferir se basta manter o LICENSE para uso comercial. Atenção: a etiqueta v1.3.18 no GitHub hoje traz a licença não comercial; o MIT está no pacote do PyPI.
- **ChatGPT (hipóteses):** (a) girar de 5 em 5 graus acha o 10º na C5? (b) que outras peças pequenas em PETG preto cabem dentro da tiara? (c) a partir de que taxa de falha 9 por placa deixa de valer?
- **Muse (validação):** aprovar ou reprovar 2 tiaras + 4 unicórnios depois do fatiamento com o STL real.
