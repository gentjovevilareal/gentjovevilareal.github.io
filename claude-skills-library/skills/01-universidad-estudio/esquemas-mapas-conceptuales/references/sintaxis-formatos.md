# Sintaxis y formatos

## Mermaid — mapa mental
```mermaid
mindmap
  root((Contracción muscular))
    Estructura
      Sarcómero
      Actina
      Miosina
    Proceso
      Potencial de acción
      Liberación de Ca2+
      Puentes cruzados
    Energía
      ATP
      Fosfocreatina
```

## Mermaid — diagrama de flujo / mapa conceptual con enlaces
```mermaid
flowchart TD
  A[Potencial de acción] -->|despolariza| B[Túbulos T]
  B -->|activa| C[Receptor de dihidropiridina]
  C -->|abre| D[Receptor de rianodina]
  D -->|libera| E[Ca2+ del retículo sarcoplásmico]
  E -->|se une a| F[Troponina C]
  F -->|desplaza| G[Tropomiosina]
  G -->|permite| H[Puentes cruzados actina-miosina]
```

## Markmap (Markdown → mapa mental interactivo)
Encabezados y listas Markdown estándar; se renderiza en markmap.js.org o la extensión de VS Code.

## Texto indentado (copiar a Xmind, Miro, Notion)
```
Contracción muscular
  Estructura
    Sarcómero
  Proceso
    ...
```

## Especificación para Canva / draw.io
Lista de nodos (id, texto, nivel, color) + lista de enlaces (origen, destino, etiqueta) + disposición sugerida.
