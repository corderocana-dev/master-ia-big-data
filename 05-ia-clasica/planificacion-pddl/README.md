# Planificación automática · PDDL

Un robot que planifica cómo desplazarse entre las estancias de una casa, modelado en **PDDL** (Planning Domain Definition Language).

| Archivo | Contenido |
|---|---|
| `dominio.pddl` | Dominio: estancias, conexiones y la acción `mover`. |
| `problema_*.pddl` | Tres problemas con distintos orígenes y destinos. |
| `solver.py` | Envía dominio y problema a un planificador online y muestra el plan obtenido. |

**Cómo usarlo**
```bash
pip install requests
python solver.py
```

**Tecnologías:** PDDL · Python
