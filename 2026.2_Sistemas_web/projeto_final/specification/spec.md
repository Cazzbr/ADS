Requisitos:

1. Persistência de Dados: O sistema deve ser dinâmico e estar conectado a um banco de dados (relacional ou não-relacional). Operações de cadastro, leitura, atualização e exclusão (CRUD) devem ser funcionais e com feedback ao usuário.

2. Validação de Dados Validação dos dados recebidos antes de salvar no banco (proteção contra dados corrompidos ou inputs maliciosos)

3. Interface e CSS: A estilização deve ser feita com CSS (pode usar pré-processadores como SASS ou frameworks como Tailwind/Bootstrap). O layout precisa ser limpo, intuitivo e com boa usabilidade.

4. Responsividade (@media queries): A interface deve se adaptar perfeitamente a diferentes tamanhos de tela. 

5. Boas Práticas e Organização: Código limpo, identado, com separação clara de responsabilidades (ex: rotas, controladores, visões)

6. Autenticação e autorização: Deve ter login/logout, e ao menos uma rota que precise de autorização


Aplicativo:
 - App para salvar e compatilhar arquivos (gdrive, onedrive)
 - Escopo:
   * Tela inicial do usuário com barra superior contendo nome do app e botões de login / logout
   * Area inferior com pastas / arquivos.
   * Tela de usuários com cadastro.
   * Apenas o dono dos arquivos pode deletar
   * Os arquivos só podem aparecer para os usuários com permissões
   * Deve ter definido um tamanho máximo de arquivo
   * E um tamanho máximo para cada conta (total do tamanho dos arquivos)
   * Os dois itens acima não serão configuráveis por conta.
- Aplicativo será feito em lucky (pasta atual com projeto inicializado).
