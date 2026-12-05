# Plantilla de mapa conceptual (Mermaid)

```mermaid
flowchart TD
  C0((CONCEPTO CENTRAL))
  C0 -->|enlace| C1[Concepto 1]
  C0 -->|enlace| C2[Concepto 2]
  C1 -->|enlace| C11[Subconcepto 1.1]
  C2 -->|enlace| C21[Subconcepto 2.1]
  C11 -.->|enlace cruzado| C21
```
