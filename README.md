# Devbrain 🧠

<p align="center">
	<img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white" alt="Python 3.10+" />
	<img src="https://img.shields.io/badge/CLI-Typer-0A7EA4?logo=python&logoColor=white" alt="Typer CLI" />
	<img src="https://img.shields.io/badge/UI-Rich-FFB000" alt="Rich UI" />
	<img src="https://img.shields.io/badge/Storage-SQLite-003B57?logo=sqlite&logoColor=white" alt="SQLite" />
	<img src="https://img.shields.io/badge/Local--first-Yes-2E8B57" alt="Local first" />
</p>

<p align="center">
	<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&duration=2200&pause=900&color=4EA1FF&center=true&vCenter=true&width=780&lines=Captura+ideas%2C+bugs+y+tareas+sin+salir+de+tu+terminal.;Your+external+developer+brain.+Always+ready." alt="Devbrain typing banner" />
</p>

---

## Español (principal)

Devbrain es una CLI rapida para capturar pensamientos de desarrollo directamente desde tu terminal.

Guarda en segundos:
- ideas
- bugs
- tareas
- notas

Todo se almacena de forma local en SQLite (`~/.devbrain/devbrain.db`).

### Por que Devbrain

Cuando estas en flujo de codigo, cambiar a otra app de notas rompe el contexto.

Devbrain te deja registrar lo importante sin salir de donde trabajas.

### Funcionalidades actuales

- `idea add "texto"` para nuevas ideas
- `bug add "texto"` para bugs
- `task add "texto"` para tareas
- `note add "texto"` para notas
- Soporte de etiquetas con `--tags` o `-t`
- `list show` para ver todas las entradas
- Filtro por tipo con `list show --type idea|bug|task|note`
- Interfaz de salida en tabla con Rich

### Uso rapido

```bash
devbrain idea add "build a CLI AI assistant" --tags ai --tags cli
devbrain bug add "crash when loading config" -t urgent
devbrain task add "refactor API module" -t backend -t cleanup
devbrain note add "remember to benchmark query speed" -t perf

devbrain list show
devbrain list show --type bug
```

### Instalacion

```bash
pipx install .
```

Opcional para desarrollo local:

```bash
pip install -e .
```

### Stack tecnico

- Python 3.10+
- Typer
- Rich
- SQLite

### Roadmap sugerido

- [x] Alta de entradas (idea, bug, task, note)
- [x] Listado de entradas
- [x] Etiquetas (`--tags`)
- [x] Filtro por tipo (`list show --type ...`)
- [ ] Busqueda por texto
- [ ] Marcar tarea completada
- [ ] Filtros por tag y fecha
- [ ] Integracion con Git

### Filosofia del proyecto

Devbrain esta hecho para ser:
- rapido
- local-first
- enfocado en developers

Tu terminal ya es tu workspace.
Ahora tambien es tu memoria.

### Comentarios

<p align="center">
	<img src="https://img.shields.io/badge/mode-build_in_public-00C853?style=for-the-badge&logo=gnubash&logoColor=black" alt="Build in public" />
</p>

```bash
[devv-jr@devbrain ~]$ ./mission.sh
> booting personal project...
> tracking ideas, bugs, tasks, notes...
> pushing updates as they ship
STATUS: ACTIVE
```

> Empece este proyecto como herramienta personal.
> Estare agregando nuevos cambios al repo, esten pendientes.
>
> by `devv-jr`

---

## English Version

Devbrain is a fast CLI to capture developer thoughts straight from your terminal.

Save instantly:
- ideas
- bugs
- tasks
- notes

Everything is stored locally in SQLite (`~/.devbrain/devbrain.db`).

### Why Devbrain

When you are in coding flow, switching to a notes app kills momentum.

Devbrain lets you capture important things without leaving your terminal.

### Current features

- `idea add "text"` for new ideas
- `bug add "text"` for bugs
- `task add "text"` for tasks
- `note add "text"` for notes
- Tags support via `--tags` / `-t`
- `list show` to display all entries
- Type filtering with `list show --type idea|bug|task|note`
- Clean Rich table output

### Quick usage

```bash
devbrain idea add "build an AI fitness app" --tags ai --tags product
devbrain bug add "null pointer in parser" -t critical
devbrain task add "add regression test" -t testing
devbrain note add "investigate sqlite indexing" -t db

devbrain list show
devbrain list show --type task
```

### Installation

```bash
pipx install .
```

For local development:

```bash
pip install -e .
```

### Philosophy

Devbrain is designed to be:
- fast
- local-first
- developer-focused

Your terminal is already your workspace.
Now it is also your memory.

### Comments

<p align="center">
	<img src="https://img.shields.io/badge/mode-building_in_public-00C853?style=for-the-badge&logo=gnubash&logoColor=black" alt="Building in public" />
</p>

```bash
[devv-jr@devbrain ~]$ ./roadmap.sh
> personal tool initialized
> features shipping continuously
> commit. improve. repeat.
STATUS: RUNNING
```

> I started this project as a personal tool.
> I will keep adding new changes to the repository, stay tuned.
>
> by `devv-jr`