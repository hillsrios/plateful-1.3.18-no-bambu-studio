# Ficha: Plateful 1.3.18

Data do teste: 23/12/2026 (UTC). Situação: **sim em peças sintéticas; projeto real não testado.**

## Resposta
Encaixa peças em menos placas? **Sim, quando o contorno é aberto ou irregular.** Não ajudou com caixas nem com o contorno irregular sozinho, e não mexe em placas com suporte.

## Resultado (A1, bico 0,4, PETG, 1 filamento)
Antes = auto-arranjo do Orca 2.5.3. Depois = Plateful com 3 mm entre peças e as zonas proibidas da A1.

| Caso sintético | Placas antes | Placas depois | Tempo fatiado (Orca) | Gramas |
|---|---:|---:|---|---|
| 4 arcos tipo tiara (164 x 136 mm) | 4 | 1 | 144 -> 119 min | 49,8 -> 49,2 |
| Misto: 3 arcos, 6 irregulares, 3 elos | 4 | 2 | 456 -> 435 min | 201,9 -> 201,2 |
| 12 irregulares | 2 | 2 | sem ganho de placas | - |
| 18 caixas de 70 mm | 2 | 2 | sem ganho de placas | - |
| 4 arcos com suporte ligado | 4 | 4 | placas mantidas como estavam (ajuste padrão) | - |

## Conferido
- O original não muda: hash igual antes e depois; a saída é outro arquivo (.packed.3mf).
- No arquivo novo mudam a posição e a rotação das peças, a lista de placas e, em alguns casos, a posição da torre de purga. O resto ficou igual byte a byte.
- Com o ajuste das zonas: folga mínima de 3 mm, nada fora da mesa, nenhuma zona proibida invadida.
- Licença do pacote 1.3.18 no PyPI: MIT (permite uso comercial). Da 1.7.0 em diante as versões conferidas são PolyForm Noncommercial.

## Não conferido
- Projeto real da ALLtistic, Bambu Studio, Windows, várias cores/AMS, impressão física.

## Riscos
1. No ajuste padrão, ele invadiu a zona de detecção do bico da A1 (X 226-256, Y 224-256) nos 4 casos sem suporte. Usar sempre --config a1_zonas.toml. As zonas vieram do relatório "Mesa cheia" (19/12).
2. Atualizar sem fixar a versão troca a licença para não comercial. Fixar 1.3.18.
3. Projeto salvo pelo Orca pode quebrar ao gravar (IndexError). Salvar pelo Bambu Studio.
4. A folga até a borda é metade da folga entre peças. A tiara real só coube 2 por placa encostando no limite da mesa (relatório de 19/12), então pode não caber 2 aqui.
5. Placa mais cheia junta mais peças numa única falha.

## Teste no PC (PowerShell, com uv instalado)
Copie o projeto e o a1_zonas.toml para uma pasta de teste. Abra o PowerShell nela e rode:

    uvx plateful@1.3.18 "copia.3mf" --clearance 3 --config a1_zonas.toml --verify

O --verify fatia no Bambu Studio e recusa o arranjo se der erro. O autor marca esse caminho como não testado no Windows.
Aceite: menos placas, --verify sem erro e pré-visualização conferida por você.
