# CLAUDE.md

ASP.NET Core 8 MVC sample (Todo app) deployed to Azure App Service + Azure SQL + Redis via `azd` (`azure.yaml`, `infra/*.bicep`).

- Build: `dotnet build` · Run: `dotnet run` (Development uses local SQL + in-memory cache)
- Schema changes: use the `ef-migration` project skill.
- Infra changes: edit `infra/resources.bicep`; don't hardcode secrets.

## Skills in this repo
- Project skills live in `.claude/skills/<name>/SKILL.md` and are versioned with the code.
- `.claude/settings.json` enables only the plugins relevant here (engineering, pdf-viewer).
  Enable others per-session if a task really needs them.
