# Reflexão sobre Comunicação entre Processos

## 1. Stubs e skeletons

Olhando a Tarefa 2, ficou bem claro o papel do stub e skeleton no RPC. Eles são como os "tradutores" que fazem a ponte entre o código local e a rede. O stub do cliente pega os argumentos da função, transforma em bytes (marshalling), manda pela rede, e quando volta, transforma de volta (unmarshalling). Do lado do servidor, o skeleton recebe os bytes, entende qual função chamar, executa, e manda a resposta. Sem esses caras, seria um caos lidar com sockets e serialização manualmente. É interessante como eles alcançam essa "transparência de distribuição" – faz parecer que tá chamando uma função local, mas na verdade é remoto. O dispatch table no skeleton é um exemplo legal disso, mapeando nomes de métodos direto para funções Python.

## 2. REST não é RPC

Fielding fala que RPC sobre HTTP quebra a ideia do REST porque o REST é sobre recursos e verbos padronizados, não sobre chamar procedimentos. Na prática, vi isso nas tarefas: na Tarefa 1 com XML-RPC, o cliente faz `proxy.calcular("soma", 7, 3)` como se fosse uma função normal, o protocolo fica escondido. Já na Tarefa 3 com REST, é `requests.post("/calculos", json={...})` – tá manipulando um recurso via HTTP. Essa diferença afeta tudo: REST é mais sobre transferir estado de recursos, RPC é sobre executar ações. Os códigos de status HTTP no REST, tipo 201 Created, ajudam a comunicar o que aconteceu de forma clara. O "contrato de interface" no REST é mais sobre convenções HTTP do que um contrato rígido.

## 3. Evolução de contrato

O .proto no gRPC é tipo um contrato sagrado – mudar `resultado` de double para string quebra tudo na compilação, forçando atualizar cliente e servidor juntos. Mas o Protobuf é inteligente com evoluções: adiciona campos opcionais como `unidade: string` sem quebrar versões antigas, desde que mantenha os números dos campos. No REST sem schema, adicionar um campo no JSON é tranquilo, mas pode dar problema se o cliente não esperar por isso. O "versionamento de contrato" no gRPC é mais seguro por causa da geração automática de código e checagem de tipos. REST depende mais de documentação como OpenAPI, que não é tão enforçada.

## 4. Escolha de tecnologia

Pra APIs públicas com parceiros externos, eu escolheria REST com JSON. É simples, todo mundo conhece, não precisa gerar código ou instalar nada especial. Qualquer app em qualquer linguagem consegue integrar fácil. Agora, pra comunicação interna entre 10 microsserviços, gRPC ganha fácil – o Protobuf é mais eficiente, a tipagem forte evita bugs bobos, e o streaming bidirecional é ótimo pra interações complexas. O "acoplamento temporal" no REST é menor porque é stateless, ajuda na escalabilidade. gRPC tem acoplamento mais forte, mas compensa com confiabilidade interna. É um balanço entre facilidade externa e performance interna.

## 5. Conexão com Labs anteriores

No Lab 04, vimos que transparência demais pode ser ruim, escondendo custos da rede e levando a código ineficiente. No RPC, o stub faz `proxy.calcular(...)` parecer local, o que pode enganar o programador a fazer chamadas síncronas demais em redes ruins, ignorando latência e falhas. Isso pode causar problemas sérios em sistemas distribuídos, tipo cascata de falhas. O "falha parcial" do teorema CAP fica mascarado pela transparência, mas precisa ser tratado com timeouts e circuit breakers. Vi isso no tratamento de `grpc.RpcError` na Tarefa 4. A lição é não confiar 100% na transparência – sempre pensar na distribuição.
