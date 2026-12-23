// Salva em SVG, ao lado de cada página, a versão parada dos gráficos do livro.
// Chamado por gerar_figuras_plotly.py. Uso: node scripts/plotly-svg.js pagina.html ...
const fs = require("fs");
const { chromium } = require("playwright");

(async () => {
  const navegador = await chromium.launch();
  const pagina = await navegador.newPage({ viewport: { width: 860, height: 460 } });
  for (const arquivo of process.argv.slice(2)) {
    await pagina.goto("file://" + arquivo);
    await pagina.waitForFunction(() => window.graficoPronto);
    const url = await pagina.evaluate(() =>
      Plotly.toImage(document.getElementById("grafico"), { format: "svg", width: 860, height: 460 }));
    const destino = arquivo.replace(/\.html$/, ".svg");
    fs.writeFileSync(destino, decodeURIComponent(url.slice(url.indexOf(",") + 1)));
    console.log(destino);
  }
  await navegador.close();
})();
