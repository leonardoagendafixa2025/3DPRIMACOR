# Vinco, CAD de embalagem (front-end, versão 1)

## Rodar
Abra `dist/vinco.html` no navegador. Para gerar de novo: `python3 build.py`.

## Código
- `src/models.js`: modelos paramétricos e cálculo de corte e vinco
- `src/viewer3d.js`: 3D em WebGL puro (a mesma função vai dentro do HTML exportado)
- `src/app.js`: prancheta CAD, arte, projeto e exportações
- `src/body.html`, `src/styles.css`: interface

## Pronto
5 modelos (cartucho reto, cartucho invertido, FEFCO 0201, bandeja, luva), cotas,
linha / retângulo / círculo / medir com atração, arte externa e interna, janela vazada,
projeto em JSON, exportação HTML 3D, SVG, DXF e PNG.
Importação de faca em PDF, SVG, DXF e DWG, com escolha de corte / vinco por cor ou camada,
reconhecimento de painéis e ajuste de ângulo, ordem e base de dobra.

## Importação
- `src/leitores.js` lê os arquivos; `src/paineis.js` reconhece os painéis.
- PDF: pdf.js 3.11.174 (Apache-2.0). DWG: LibreDWG via @mlightcad/libredwg-web 0.9.4 (**GPL-3.0**:
  distribuir o aplicativo com ele obriga a seguir a GPL; para produto fechado, trocar o leitor ou
  fazer a conversão fora do aplicativo).
- Testado: SVG, DXF e PDF gerados a partir dos 5 modelos. DWG só com arquivos de exemplo do LibreDWG.
- Textos, cotas, hachuras, XLINE, 3D e blocos de tabela não são lidos. Vincos curvos dobram pela corda.

## Ainda não faz
- Editar a estrutura livremente: linhas desenhadas à mão não criam painéis dobráveis
- Arcos, offset, aparar, estender, espelhar
- Compensação de espessura; PDF de faca com cores especiais
- Biblioteca ECMA/FEFCO ampla

## Próximos passos sugeridos
1. Transformar desenho livre em painéis (detectar contornos e escolher os vincos e ângulos)
2. Compensação por material
3. Testar a importação com facas reais de produção
