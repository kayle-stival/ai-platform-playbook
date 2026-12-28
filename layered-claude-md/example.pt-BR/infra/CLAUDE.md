# CLAUDE.md: infra

> Regras gerais: [CLAUDE.md da raiz](../CLAUDE.md). Aqui, só o que é da infraestrutura.

## Foco
Infraestrutura em Terraform, pipeline e custo.

## Regras da infraestrutura
- Rodar `terraform fmt` e `terraform validate` antes de todo commit
- Mostrar o `terraform plan` e esperar o OK; nunca rodar `terraform apply`
