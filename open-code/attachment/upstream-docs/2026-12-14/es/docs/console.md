---
url: https://opencode.ai/es/docs/console/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: b7f2369013d4c1e7fdfc076f20e1e193a4f4540d6b97877343368e04dcdd7ca2
---
# Introducción a Console

[OpenCode Console](https://opencode.ai/console) es un servicio opcional que aporta ventajas adicionales al usar OpenCode,
por tu cuenta o en equipo.

- [Espacios de trabajo](/es/docs/console/workspaces) para compartir el acceso con tu [equipo](/es/docs/console/members)
- [Inferencia](/es/docs/console/models) para modelos propietarios y de código abierto
- [Proveedores](/es/docs/console/providers) para conectar tus propias cuentas de proveedor a través del gateway de Console
- Seguimiento del uso y controles de [presupuesto](/es/docs/console/budgets)
- Políticas para controlar el comportamiento de OpenCode en todo el equipo
- [Búsqueda web](/es/docs/console/websearch)
- [Harnesses](/es/docs/console/harnesses) para usar los modelos de Console desde Claude Code, Codex y otros agentes
- [OpenCode Go, Go Plus y Go Teams](/es/docs/console/go), suscripciones mensuales de $10, $40 y $20 por miembro para acceder a modelos de código abierto

## Primeros pasos

No necesitas un equipo para usar Console. Todas las cuentas empiezan con un espacio de trabajo **Personal** en el que solo estás tú.

1. Inicia sesión en [Console](https://opencode.ai/console).
2. Suscríbete a [Go](/es/docs/console/go), agrega [créditos](/es/docs/console/billing#add-credits) o conecta un [proveedor](/es/docs/console/providers).
3. Ejecuta `/connect` en OpenCode y elige el espacio de trabajo.
4. De forma opcional, [invita](/es/docs/console/members#invite-members) a tu equipo.

```text
/connect
```

## Políticas

Las reglas de Providers y Tools de la página Policies se aplican a todos los clientes
de OpenCode conectados al espacio de trabajo. Llegan en forma de reglas de
[política](/es/docs/policies#console) que tienen prioridad sobre la configuración de usuario y
de proyecto del miembro, y surten efecto en aproximadamente un minuto. Las preferencias
gestionadas y el archivo de configuración del sistema siguen teniendo prioridad sobre
las políticas del espacio de trabajo; consulta el [orden de prioridad](/es/docs/policies#precedence).