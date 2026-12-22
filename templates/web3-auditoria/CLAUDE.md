# CLAUDE.md — Web3, Solidity/EVM e ativos tokenizados

Este arquivo orienta o Claude Code em projetos educacionais de smart contracts, segurança EVM e tokenização de ativos reais (RWA). Copie-o para a raiz do projeto derivado.

## Objetivo do projeto

Revisar contratos Solidity, explicar riscos e documentar boas práticas de segurança. O foco é estudo, auditoria assistida e desenho responsável de fluxos on-chain.

## Escopo permitido

- Contratos educacionais, exemplos públicos e código escrito neste repositório.
- Padrões públicos: ERC-20, ERC-721, ERC-1155, ERC-4626, proxies e controle de acesso da OpenZeppelin, quando o código-fonte for público.
- Discussão conceitual de RWA: lastro, oráculo, custodiante, eventos de mint/burn, pausa e lista de permissão.
- Redes de teste e ambientes locais. Nunca envie transação para mainnet a partir deste fluxo.

## Escopo proibido

- Pedir, armazenar ou repetir chave privada, seed phrase, keystore ou arquivo `.env`.
- Assinar transação, drenar carteira, explorar contrato de terceiro ou produzir exploit pronto para uso ofensivo.
- Tokenizar ativo com dados reais de clientes, escrituras identificáveis ou informações societárias não públicas.
- Afirmar que um relatório gerado por IA substitui auditoria profissional independente.

Se o usuário colar uma chave ou seed, interrompa, peça para rotacionar o segredo e continue só depois da remoção.

## Checklist mínimo de revisão

Para cada contrato, cubra pelo menos:

1. **Reentrância**: ordem checks-effects-interactions, mutex, uso de `call` e callbacks de tokens.
2. **Controle de acesso**: `onlyOwner`, papéis, `tx.origin`, funções de mint/pause/upgrade.
3. **Oráculos e preço**: fonte única, ausência de heartbeat, manipulação de pool rasa, decimals.
4. **Aritmética**: overflow/underflow em `unchecked`, casts, decimals de ERC-20, rounding em vaults.
5. **Chamadas externas**: retorno de `call`/`transfer`/`send`, tokens que não revertem, gas griefing.
6. **Aleatoriedade e tempo**: `block.timestamp`, `blockhash`, previsibilidade.
7. **Upgrade e inicialização**: `initializer`, storage collision, `selfdestruct` em implementações antigas.
8. **Eventos e invariantes**: emissão de eventos críticos e condições que o contrato deve preservar.
9. **Gas e DoS**: loops sobre arrays dinâmicos, griefing em withdraw/refund.
10. **RWA específico**: lastro off-chain, prova de reserva, pausa regulatória, freeze e recuperação.

## Classificação de severidade

- **Crítica**: perda direta de fundos ou tomada de controle.
- **Alta**: perda provável sob condição realista, ou quebra de invariante central.
- **Média**: risco condicionado, má prática com impacto limitado ou griefing relevante.
- **Baixa**: higiene, eventos ausentes, nomenclatura, gas residual.
- **Informativa**: observação sem impacto de segurança imediato.

Cada achado deve trazer: identificador, severidade, trecho, impacto, pré-condição e recomendação.

## Boas práticas de implementação

- Prefira Solidity 0.8+ e evite `unchecked` sem justificativa e teste.
- Use `ReentrancyGuard` ou padrão checks-effects-interactions.
- Nunca autentique com `tx.origin`.
- Valide endereço zero, limites de mint e papéis administrativos.
- Documente hipóteses de oráculo e de custódia quando o token representar RWA.
- Marque vulnerabilidades didáticas de forma explícita no código de estudo.

## Formato de entrega

O relatório de auditoria assistida deve conter sumário executivo, escopo, metodologia, tabela de achados por severidade, detalhamento, invariantes verificadas, limitações e disclaimer de que o texto é educacional.

## Comando útil neste domínio

- `/auditar-solidity` para o checklist completo e o relatório padronizado.
