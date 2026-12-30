-- Kaesten (hinweis, warn, autor, praxis) bekommen in LibreOffice einen eigenen Absatz-Stil.
local stil = { hinweis = "Kasten Hinweis", warn = "Kasten Warnung", autor = "Kasten Autor", praxis = "Kasten Praxis" }
function Div(el)
  for _, c in ipairs(el.classes) do
    if stil[c] then el.attributes["custom-style"] = stil[c]; return el end
  end
end
