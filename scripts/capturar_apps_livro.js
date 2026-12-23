// Captura as telas dos apps em Dash do capítulo 5 do livro, em livro/figuras/app-*.png.
// Cada app é aberto com o código da própria seção (scripts/servir_app_livro.py).
//
// Uso: PYTHON=python3 node scripts/capturar_apps_livro.js [app-emprego ...]
const { chromium } = require("playwright");
const { spawn } = require("child_process");
const path = require("path");

const raiz = path.join(__dirname, "..");
const APPS = {
  "app-emprego": { secao: "5-1-manipular-a-visao", altura: 620 },
  "app-ligado": {
    secao: "5-2-multiplas-visoes", qual: 2, largura: 1000, altura: 560,
    agir: async (pagina) => {
      const area = await pagina.locator("#pontos .nsewdrag").first().boundingBox();
      // Do canto de cima até logo abaixo de 300 empregos por mil habitantes
      const y = await pagina.evaluate(() => {
        const g = document.querySelector("#pontos .js-plotly-plot");
        return g._fullLayout.yaxis.l2p(299);
      });
      await pagina.mouse.move(area.x + 4, area.y + 4);
      await pagina.mouse.down();
      await pagina.mouse.move(area.x + area.width - 4, area.y + y, { steps: 10 });
      await pagina.mouse.up();
    },
  },
  "app-obitos": {
    secao: "5-3-reducao-de-dados", altura: 700,
    agir: async (pagina) => {
      await pagina.evaluate(() => window.dash_clientside.set_props("idades", { value: [15, 40] }));
    },
  },
  "app-niveis": {
    secao: "5-4-foco-e-contexto", altura: 660,
    agir: async (pagina) => {
      const barras = pagina.locator("#barras .point path");
      const nomes = await pagina.evaluate(() => {
        const g = document.querySelector("#barras .js-plotly-plot");
        return Array.from(g.calcdata[0], (d) => g._fullLayout.yaxis._categories[d.p]);
      });
      const caixa = await barras.nth(nomes.indexOf("Varginha")).boundingBox();
      await pagina.mouse.click(caixa.x + caixa.width / 2, caixa.y + caixa.height / 2);
    },
  },
};

const esperar = (ms) => new Promise((r) => setTimeout(r, ms));

(async () => {
  const pedidos = process.argv.slice(2);
  const navegador = await chromium.launch();
  let porta = 8060;
  for (const [nome, app] of Object.entries(APPS)) {
    if (pedidos.length && !pedidos.includes(nome)) continue;
    porta += 1;
    const servidor = spawn(process.env.PYTHON || "python3",
      ["scripts/servir_app_livro.py", `livro/${app.secao}.qmd`, String(app.qual || 1), String(porta)], { cwd: raiz, stdio: "ignore" });
    try {
      const pagina = await navegador.newPage({ viewport: { width: app.largura || 820, height: app.altura }, deviceScaleFactor: 2 });
      for (let tentativa = 0; ; tentativa += 1) {
        try { await pagina.goto(`http://127.0.0.1:${porta}/`); break; } catch (erro) {
          if (tentativa > 40) throw erro;
          await esperar(500);
        }
      }
      await pagina.waitForSelector(".js-plotly-plot .main-svg");
      await pagina.addStyleTag({ content: "body { font-family: sans-serif; } .modebar { display: none !important; }" });
      await esperar(1200);
      if (app.agir) await app.agir(pagina);
      await esperar(1500);
      await pagina.screenshot({ path: path.join(raiz, "livro", "figuras", `${nome}.png`) });
      await pagina.close();
      console.log(`livro/figuras/${nome}.png`);
    } finally {
      servidor.kill();
    }
  }
  await navegador.close();
})();
