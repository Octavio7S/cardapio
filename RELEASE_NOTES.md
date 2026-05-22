# Release Notes

Data: 2026-05-22

Resumo das mudanças realizadas e verificação final:

- Adicionados/alterados arquivos:
  - `menu/views.py`: adicionada `institutional_home`.
  - `menu/urls.py`: rota para a view institucional adicionada.
  - `menu/templates/menu/institutional_home.html`: arquivo de template não versionado (existente localmente).
  - `README.md`: instruções de uso e comandos.

- Testes: nenhum teste presente (`menu/tests.py` vazio). Comando `python3 manage.py test` não executou testes.

- Migrações: todas as migrações do app `menu` aplicadas; nenhum arquivo de migração pendente.

Próximos passos sugeridos:

- Adicionar testes em `menu/tests.py` cobrindo views e modelos.
- Verificar conteúdo do template institucional e integrá-lo ao repositório, se desejado.
