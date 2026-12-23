-- As questões ficam num arquivo só, _questoes.qmd, usado nos slides e na página de
-- questões. Este filtro decide como a resposta (::: {.resposta}) aparece em cada um:
--   slides: um slide novo, logo depois da pergunta;
--   página: um quadro fechado, que o aluno abre depois de tentar.
local questao = nil

function Pandoc(doc)
  local blocos = pandoc.Blocks({})
  local slides = quarto.doc.is_format("revealjs")
  for _, b in ipairs(doc.blocks) do
    if b.t == "Header" and b.level == 2 then
      questao = pandoc.utils.stringify(b):match("^Questão (%d+)")
      if questao then b.identifier = "questao-" .. questao end
    end
    if b.t == "Div" and b.classes:includes("resposta") then
      if slides then
        blocos:insert(pandoc.Header(2, "Questão " .. questao .. ": resposta comentada",
          pandoc.Attr("questao-" .. questao .. "-resposta", { "smaller" })))
        blocos:extend(b.content)
      else
        -- quarto.Callout devolve dois valores; insert só aceita o primeiro.
        local quadro = quarto.Callout({ type = "tip", collapse = true, icon = false,
          title = "Resposta comentada da questão " .. questao, content = b.content })
        blocos:insert(quadro)
      end
    else
      blocos:insert(b)
    end
  end
  doc.blocks = blocos
  return doc
end
