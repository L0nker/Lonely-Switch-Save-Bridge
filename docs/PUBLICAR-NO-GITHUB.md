# Publicar no GitHub

Este projeto já está organizado como repositório Git.

## Enviar uma cópia local

```bash
git init
git add .
git commit -m "chore: initial release 1.0.0"
git branch -M main
git remote add origin https://github.com/L0nker/Lonely-Switch-Save-Bridge.git
git push -u origin main
```

O GitHub Actions executa os testes após push e pull requests.

## Criar uma release

1. Abra **Releases → Draft a new release**.
2. Crie a tag `v1.0.0`.
3. Use o título `Lonely Switch Save Bridge 1.0.0`.
4. Copie as notas de `CHANGELOG.md`.
5. Não inclua saves pessoais, `.nx_save_meta.bin`, chaves do console ou dumps de jogos.
