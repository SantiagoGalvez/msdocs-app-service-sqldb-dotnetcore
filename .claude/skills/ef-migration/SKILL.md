---
name: ef-migration
description: Add, review, or apply an Entity Framework Core migration in this repo (DotNetCoreSqlDb, MyDatabaseContext, SQL Server). Use when a model in Models/ changes, when the user asks to "add a migration", "update the database schema", or when the azd migrations bundle fails. Not for Azure infra changes in infra/*.bicep.
---

# EF Core migration (DotNetCoreSqlDb)

Context: .NET 8, EF Core 8.0.6, `Data/MyDatabaseContext.cs`, migrations in `Migrations/`.
Dev uses `ConnectionStrings:MyDbConnection` (dev container SQL Server on localhost).
Production uses `AZURE_SQL_CONNECTIONSTRING`; schema is applied in App Service by the
`migrationsbundle` built in the azd `prepackage` hook (see `azure.yaml`).

## Steps

1. Make sure the tool is available: `dotnet tool list -g | grep dotnet-ef || dotnet tool install -g dotnet-ef --version 8.*`
2. Build first: `dotnet build` — fix errors before creating a migration.
3. Create it with a PascalCase name describing the change:
   `dotnet ef migrations add <Name>`
4. Review the generated `Migrations/*_<Name>.cs`:
   - Flag any `DropColumn`, `DropTable`, or `AlterColumn` that narrows a type — these lose data.
   - Confirm `MyDatabaseContextModelSnapshot.cs` changed consistently.
5. Apply locally only if a dev database is reachable: `dotnet ef database update`.
6. Verify the production path still builds: `dotnet ef migrations bundle --runtime linux-x64 --force -o migrationsbundle`, then delete `migrationsbundle` (it must not be committed).

## Don'ts

- Never edit an already-applied migration (`20240621154946_InitialCreate`); add a new one.
- Never put real connection strings in `appsettings*.json`.
