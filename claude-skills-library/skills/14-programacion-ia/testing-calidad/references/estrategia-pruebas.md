# Estrategia de pruebas

## Pirámide
| Nivel | Qué prueba | Herramientas | Proporción |
|---|---|---|---|
| Unitarias | Funciones y componentes aislados | pytest, Jest, Vitest | Muchas, rápidas |
| Integración | Módulos juntos (API + base de datos) | pytest con base de datos de prueba, Supertest, Testing Library | Bastantes |
| End-to-end | Flujos completos en el navegador o la app | Playwright, Cypress, Detox/Maestro (móvil) | Pocas, los flujos críticos |
| Manual/exploratoria | Lo que la automatización no ve | Checklists, sesiones exploratorias | Antes de cada lanzamiento |

## Ejemplo (pytest)
```python
# calculos.py
def srpe(rpe: float, minutos: float) -> float:
    if not 0 <= rpe <= 10:
        raise ValueError("RPE fuera de rango 0-10")
    if minutos < 0:
        raise ValueError("Minutos negativos")
    return rpe * minutos

# test_calculos.py
import pytest
from calculos import srpe

def test_srpe_calcula_producto():
    assert srpe(7, 90) == 630

@pytest.mark.parametrize("rpe", [-1, 11])
def test_srpe_rechaza_rpe_fuera_de_rango(rpe):
    with pytest.raises(ValueError):
        srpe(rpe, 60)
```

## Buenas prácticas
- Patrón Arrange-Act-Assert; un motivo de fallo por test.
- Datos de prueba realistas pero ficticios (nunca datos reales de salud).
- Mocks solo en fronteras externas (APIs de terceros, reloj, red).
- La cobertura es un indicador, no un objetivo (mejor cubrir lo crítico que perseguir el 100 %).
- Tests deterministas (sin dependencias del orden, la hora o la red).

## Otras pruebas
- Accesibilidad: axe-core (con Playwright), Lighthouse.
- Rendimiento: Lighthouse/Web Vitals (frontend), k6 o Locust (carga del backend).
- Seguridad: dependencias (npm audit, pip-audit, Dependabot), análisis estático (ver `ciberseguridad`).

## CI (GitHub Actions, ejemplo mínimo)
```yaml
name: tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: { python-version: "3.12" }
      - run: pip install -r requirements.txt pytest
      - run: pytest -q
```

## Checklist antes de lanzar
Flujos críticos probados en dispositivos y navegadores objetivo · errores gestionados con mensajes útiles · copias de seguridad · monitorización de errores · textos legales · rendimiento aceptable en móvil con red lenta · accesibilidad básica.
