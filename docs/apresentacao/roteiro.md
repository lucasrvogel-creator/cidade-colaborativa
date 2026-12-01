# Roteiro da apresentação

Vídeo acadêmico com capturas reais do site, trechos de código e narração gerada por IA.

## 1. CidadeColaborativa

Este é o Cidade Colaborativa, um projeto acadêmico de monitoramento urbano desenvolvido para Rio do Sul. A proposta é reunir relatos da comunidade em um só lugar, com localização no mapa, acompanhamento e organização por tipo de problema. Nesta apresentação, vamos conhecer as telas e entender o básico do código em PHP.

## 2. Mapa e consulta pública

O mapa mostra as ocorrências públicas da plataforma. É possível filtrar por categoria, bairro, situação e período. Cada marcador representa um relato, e seus detalhes ajudam a entender o problema. Os registros usados nesta apresentação são exemplos de demonstração. Eles não representam ocorrências reais nem chamados abertos na prefeitura.

## 3. O papel do cidadão

O cidadão entra em sua conta para registrar uma ocorrência. O formulário solicita título, categoria, descrição e bairro. Também permite indicar o local no mapa ou pelas coordenadas e adicionar fotografias. Antes de enviar, a pessoa revisa as informações e confirma sua responsabilidade pelo conteúdo. O registro começa pendente de análise.

## 4. Detalhes e acompanhamento

A tela de detalhes reúne descrição, situação e localização do relato. Após a publicação, outras pessoas podem consultar a ocorrência. O autor acompanha as mudanças pela sua área e pelas notificações. Na captura, estamos usando uma sessão administrativa para apresentar as telas; o sistema adapta os acessos conforme o perfil de cada conta.

## 5. Atendimento e situações

O operador pode consultar os chamados e atualizar suas situações. Essa mesma função também está disponível ao administrador. A mudança exige uma justificativa e precisa seguir as transições permitidas pelo sistema. Cada alteração gera histórico, notificação ao autor e auditoria. Assim, o acompanhamento fica registrado, em vez de depender apenas de uma mensagem informal.

## 6. Gestão de bairros e cadastros

O administrador possui acesso aos cadastros de bairros, categorias, usuários, avisos e dados hidrológicos. Nesta tela, ele pode adicionar um bairro, editar seu nome ou desativá-lo. A desativação preserva os vínculos dos registros antigos. Na gestão de usuários, é possível criar contas e definir quem será cidadão, operador ou administrador.

## 7. Cotas da Defesa Civil

O projeto inclui cotas de inundação de quinhentas e cinquenta e cinco ruas, importadas da tabela pública da Defesa Civil de Rio do Sul. A consulta foi registrada em vinte e cinco de novembro de dois mil e vinte e seis. Os valores mantêm a referência da régua da Ponte Dom Tito Buss. Essa tabela não informa o nível atual do rio e não é uma previsão de enchente.

## 8. Indicadores

Os indicadores resumem os relatos públicos por situação, categoria e bairro. Esses números são calculados a partir do banco de dados. A página avisa quando existem dados demonstrativos. O volume de registros também depende da participação das pessoas, por isso não deve ser interpretado sozinho como medida da gravidade dos problemas de uma região.

## 9. Como o PHP organiza o projeto

Agora vamos ao funcionamento interno. O projeto segue a organização MVC: modelos, views e controladores. O navegador faz uma requisição; a rota identifica qual controlador deve responder; o controlador chama as regras e consultas necessárias; e uma view PHP monta a página. Essa separação facilita localizar o código de cada responsabilidade.

## 10. Rotas e permissões

No arquivo de rotas, cada endereço é associado a um método do controlador e a uma permissão. Por exemplo, o cadastro administrativo exige o perfil de administrador, enquanto a fila de chamados aceita a equipe de atendimento. A segurança é verificada pelo PHP. Portanto, esconder um botão no menu não é a única proteção contra acesso indevido.

## 11. Validação e regras de negócio

O serviço de ocorrências concentra regras importantes. Ele confere o tamanho dos textos, as coordenadas, a categoria e o bairro. Também verifica se a subcategoria pertence à categoria selecionada. Ao atualizar uma situação, o serviço valida a permissão da equipe e registra as alterações relacionadas dentro de uma transação.

## 12. Banco de dados com PDO

A classe de banco de dados centraliza a conexão por PDO. As consultas usam comandos preparados e parâmetros, separando os dados enviados pelo usuário do comando SQL. As transações ajudam a manter consistência: se uma etapa falhar, as alterações daquele conjunto podem ser desfeitas. Senhas de usuários são armazenadas como hash.

## 13. Telas e recursos do navegador

Nas views, o PHP combina HTML com os dados recebidos do controlador. A função de escape evita que textos sejam interpretados como código HTML. O Bootstrap organiza a interface; o Leaflet apresenta os mapas; e o Chart JS desenha os gráficos. O JavaScript complementa as interações, enquanto as validações essenciais permanecem no servidor.

## 14. Conclusão

O Cidade Colaborativa reúne cadastro de ocorrências, atendimento com histórico, gestão administrativa, mapa e consulta de cotas. O código e a documentação estão organizados no GitHub, com commits por etapa. Como próximos passos, o projeto pode receber validação com usuários e melhorias de integração. Esta é uma aplicação acadêmica, sem vínculo com o atendimento oficial do município.

