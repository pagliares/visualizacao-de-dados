// Fotografa os gráficos interativos do livro (livro/figuras/int-*.html) para o PDF.
//
// Uso: node scripts/capturar_interativos_livro.js [nome ...]
// Precisa do Playwright com o Chromium (npm install --no-save playwright).
// Rode antes scripts/gerar_interativos_livro.py.

const fs = require("fs");
const path = require("path");
const { pathToFileURL } = require("url");
const { chromium } = require("playwright");

const pasta = path.resolve(__dirname, "..", "livro", "figuras");
// Tamanho em pixels e, se houver, a posição do mouse.
const OPCOES = {
  "int-mapa-de-pontos": { altura: 480, mouse: [406, 184] },
  "int-emprego": { altura: 440, mouse: [507, 250] },
  "int-treemap-cafe": { altura: 460 },
  "int-mapa-emprego": { altura: 460 },
  "int-relevo": { altura: 480 },
  "int-populacao-aneis": { altura: 540 },
  "int-rede-varginha": { altura: 460 },
  "int-ordem": { altura: 480 },
  "int-matriz-ligada": { altura: 560, arraste: [80, 40, 230, 180] },
  "int-janela": { altura: 460 },
};

(async () => {
  const nomes = process.argv.slice(2).length ? process.argv.slice(2)
    : fs.readdirSync(pasta).filter((f) => /^int-.*\.html$/.test(f)).map((f) => f.slice(0, -5));
  const navegador = await chromium.launch();
  for (const nome of nomes) {
    const { largura = 820, altura = 440, mouse, arraste } = OPCOES[nome] || {};
    const pagina = await navegador.newPage({ viewport: { width: largura, height: altura }, deviceScaleFactor: 2 });
    await pagina.goto(pathToFileURL(path.join(pasta, `${nome}.html`)).href);
    await pagina.waitForFunction(() => window.graficoPronto);
    await pagina.addStyleTag({ content: ".modebar { display: none !important; }" });
    if (mouse) await pagina.mouse.move(...mouse, { steps: 4 });
    if (arraste) {
      await pagina.mouse.move(arraste[0], arraste[1]);
      await pagina.mouse.down();
      await pagina.mouse.move(arraste[2], arraste[3], { steps: 10 });
      await pagina.mouse.up();
    }
    await pagina.waitForTimeout(700);
    await pagina.screenshot({ path: path.join(pasta, `${nome}.png`) });
    await pagina.close();
    console.log(`livro/figuras/${nome}.png`);
  }
  await navegador.close();
})();
